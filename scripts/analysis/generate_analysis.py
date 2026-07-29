#!/usr/bin/env python3
"""Generate docs/graph_analysis.html with D3.js + Chart.js interactive visualizations.

Produces a self-contained HTML page with:
- Heatmap of paper distribution across taxonomy cells (agent_type x environment x capability)
- Timeline of publications over time
- Bar charts by agent_type, environment, capability
- Interactive filtering and tooltips
"""

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AGENT_TYPE_ORDER = ["npc-character", "embodied-agent", "planning-agent", "multi-agent"]
ENVIRONMENT_ORDER = ["vr-xr", "game-engine", "simulated", "mixed-reality"]
CAPABILITY_ORDER = [
    "perception",
    "navigation",
    "dialogue",
    "social",
    "generative",
    "planning",
]

AGENT_TYPE_COLORS = {
    "npc-character": "#58a6ff",
    "embodied-agent": "#3fb950",
    "planning-agent": "#d29922",
    "multi-agent": "#f0883e",
}
ENVIRONMENT_COLORS = {
    "vr-xr": "#a5d6ff",
    "game-engine": "#7ee787",
    "simulated": "#d29922",
    "mixed-reality": "#db6d8a",
}
CAPABILITY_COLORS = {
    "perception": "#58a6ff",
    "navigation": "#3fb950",
    "dialogue": "#d29922",
    "social": "#f0883e",
    "generative": "#db6d8a",
    "planning": "#7ee787",
}


def parse_papers(yaml_path):
    with open(yaml_path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data.get("papers", [])


def compute_stats(entries):
    at_counter = Counter()
    env_counter = Counter()
    cap_counter = Counter()
    at_env = defaultdict(lambda: defaultdict(int))
    at_cap = defaultdict(lambda: defaultdict(int))
    env_cap = defaultdict(lambda: defaultdict(int))
    pub_dates = []
    venue_counter = Counter()

    for e in entries:
        at = e.get("agent_type", "unknown")
        env = e.get("environment", "unknown")
        cap = e.get("capability", "unknown")

        at_counter[at] += 1
        env_counter[env] += 1
        cap_counter[cap] += 1
        at_env[at][env] += 1
        at_cap[at][cap] += 1
        env_cap[env][cap] += 1

        d = e.get("date", "")
        if d and len(d) >= 7:
            pub_dates.append((d[:7], at, env, cap))

        v = e.get("venue", "")
        if v:
            venue_counter[v] += 1
        else:
            venue_counter["Unknown/None"] += 1

    return {
        "at_counter": at_counter,
        "env_counter": env_counter,
        "cap_counter": cap_counter,
        "at_env": at_env,
        "at_cap": at_cap,
        "env_cap": env_cap,
        "pub_dates": pub_dates,
        "venue_counter": venue_counter,
    }


def compute_timeline(pub_dates):
    ym_set = sorted(set(ym for ym, _, _, _ in pub_dates))
    if not ym_set:
        ym_set = ["2024-01"]

    ym_at_counter = defaultdict(lambda: Counter())
    ym_env_counter = defaultdict(lambda: Counter())
    ym_cap_counter = defaultdict(lambda: Counter())
    ym_total_counter = Counter()

    for ym, at, env, cap in pub_dates:
        ym_at_counter[ym][at] += 1
        ym_env_counter[ym][env] += 1
        ym_cap_counter[ym][cap] += 1
        ym_total_counter[ym] += 1

    at_series = {}
    for at in AGENT_TYPE_ORDER:
        at_series[at] = [ym_at_counter[ym].get(at, 0) for ym in ym_set]

    env_series = {}
    for env in ENVIRONMENT_ORDER:
        env_series[env] = [ym_env_counter[ym].get(env, 0) for ym in ym_set]

    cap_series = {}
    for cap in CAPABILITY_ORDER:
        cap_series[cap] = [ym_cap_counter[ym].get(cap, 0) for ym in ym_set]

    total_series = [ym_total_counter[ym] for ym in ym_set]

    cum_total = []
    t = 0
    for v in total_series:
        t += v
        cum_total.append(t)

    cum_at = {}
    for at in AGENT_TYPE_ORDER:
        cum = []
        s = 0
        for v in at_series[at]:
            s += v
            cum.append(s)
        cum_at[at] = cum

    return {
        "labels": ym_set,
        "at_series": at_series,
        "env_series": env_series,
        "cap_series": cap_series,
        "total": total_series,
        "cum_total": cum_total,
        "cum_at": cum_at,
    }


def compute_3d_heatmap(entries):
    """Compute 3D heatmap: agent_type x environment x capability."""
    heat = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for e in entries:
        at = e.get("agent_type", "unknown")
        env = e.get("environment", "unknown")
        cap = e.get("capability", "unknown")
        heat[at][env][cap] += 1
    return heat


def compute_year_stats(pub_dates):
    year_total = defaultdict(int)
    year_at = defaultdict(lambda: defaultdict(int))
    year_env = defaultdict(lambda: defaultdict(int))
    for ym, at, env, _ in pub_dates:
        y = ym[:4]
        year_total[y] += 1
        year_at[y][at] += 1
        year_env[y][env] += 1
    years_sorted = sorted(year_total.keys())
    return {
        "years": years_sorted,
        "totals": [year_total[y] for y in years_sorted],
        "at_data": {
            y: [year_at[y].get(at, 0) for at in AGENT_TYPE_ORDER] for y in years_sorted
        },
    }


def build_graph_data(entries):
    nodes = []
    edges = []
    edge_set = set()
    venue_groups = defaultdict(list)
    atyear_groups = defaultdict(list)

    for i, e in enumerate(entries):
        d = e.get("date", "")
        year = d[:4] if d and len(d) >= 4 else "2026"
        nodes.append(
            {
                "id": i,
                "title": e.get("title", ""),
                "at": e.get("agent_type", "unknown"),
                "env": e.get("environment", "unknown"),
                "cap": e.get("capability", "unknown"),
                "year": year,
                "url": e.get("url", ""),
            }
        )
        v = e.get("venue", "")
        if v:
            venue_groups[v].append(i)
        at = e.get("agent_type", "unknown")
        atyear_groups[(at, year)].append(i)

    for v, ids in venue_groups.items():
        if len(ids) < 2:
            continue
        ids_sorted = sorted(ids)
        for idx in range(len(ids_sorted)):
            for jdx in range(idx + 1, min(idx + 6, len(ids_sorted))):
                key = (ids_sorted[idx], ids_sorted[jdx])
                if key not in edge_set:
                    edge_set.add(key)
                    edges.append(
                        {
                            "source": ids_sorted[idx],
                            "target": ids_sorted[jdx],
                            "strength": 0.5,
                        }
                    )

    for (at, yr), ids in atyear_groups.items():
        if len(ids) < 2 or len(ids) > 20:
            continue
        ids_sorted = sorted(ids)
        for idx in range(len(ids_sorted)):
            for jdx in range(idx + 1, min(idx + 4, len(ids_sorted))):
                key = (ids_sorted[idx], ids_sorted[jdx])
                if key not in edge_set:
                    edge_set.add(key)
                    edges.append(
                        {
                            "source": ids_sorted[idx],
                            "target": ids_sorted[jdx],
                            "strength": 0.2,
                        }
                    )

    node_degree = Counter()
    for edge in edges:
        s = edge["source"]
        t = edge["target"]
        if isinstance(s, dict):
            s = s["id"]
        if isinstance(t, dict):
            t = t["id"]
        node_degree[s] += 1
        node_degree[t] += 1

    max_degree = max(node_degree.values()) if node_degree else 1
    for i, n in enumerate(nodes):
        n["degree"] = node_degree.get(i, 0)
        n["normDegree"] = (
            round(node_degree.get(i, 0) / max_degree, 3) if max_degree > 0 else 0
        )

    return nodes, edges, node_degree, max_degree


def build_html(
    entries, stats, timeline, heat3d, year_stats, graph_nodes, graph_edges, max_degree
):
    total = len(entries)
    at_counter = stats["at_counter"]
    env_counter = stats["env_counter"]
    cap_counter = stats["cap_counter"]
    at_env = stats["at_env"]
    at_cap = stats["at_cap"]
    venue_counter = stats["venue_counter"]

    at_vals = [at_counter.get(a, 0) for a in AGENT_TYPE_ORDER]
    env_vals = [env_counter.get(e, 0) for e in ENVIRONMENT_ORDER]
    cap_vals = [cap_counter.get(c, 0) for c in CAPABILITY_ORDER]
    at_colors = [AGENT_TYPE_COLORS[a] for a in AGENT_TYPE_ORDER]
    env_colors_list = [ENVIRONMENT_COLORS[e] for e in ENVIRONMENT_ORDER]
    cap_colors_list = [CAPABILITY_COLORS[c] for c in CAPABILITY_ORDER]

    at_env_heat = [[at_env[a][e] for e in ENVIRONMENT_ORDER] for a in AGENT_TYPE_ORDER]
    at_cap_heat = [[at_cap[a][c] for c in CAPABILITY_ORDER] for a in AGENT_TYPE_ORDER]

    tl = timeline
    ys = year_stats
    num_edges = len(graph_edges)
    num_nodes = len(graph_nodes)

    def js(s):
        return json.dumps(s)

    sorted_entries = sorted(entries, key=lambda x: x.get("date", ""), reverse=True)
    recent_rows = ""
    for e in sorted_entries[:20]:
        date = e.get("date", "")
        title = e.get("title", "")
        at = e.get("agent_type", "")
        env = e.get("environment", "")
        cap = e.get("capability", "")
        url = e.get("url", "")
        recent_rows += f'<tr><td>{date}</td><td><a href="{url}" target="_blank">{title}</a></td><td>{at}</td><td>{env}</td><td>{cap}</td></tr>\n'

    def get_dates(dim, val):
        dates = sorted(
            [e.get("date", "") for e in entries if e.get(dim) == val and e.get("date")]
        )
        return f"{dates[0]} – {dates[-1]}" if dates else "N/A"

    recent_papers_rows = ""
    for e in sorted_entries[:15]:
        date = e.get("date", "")
        title = e.get("title", "")
        at = e.get("agent_type", "")
        env = e.get("environment", "")
        cap = e.get("capability", "")
        url = e.get("url", "")
        recent_papers_rows += f'<tr><td>{date}</td><td><a href="{url}" target="_blank">{title}</a></td><td>{at}</td><td>{env}</td><td>{cap}</td></tr>\n'

    date_ranges_at = "\n".join(
        f'<div class="stat-card"><div class="num">{get_dates("agent_type", a)}</div><div class="label">{a} ({at_counter.get(a, 0)} papers)</div></div>'
        for a in AGENT_TYPE_ORDER
    )
    date_ranges_env = "\n".join(
        f'<div class="stat-card"><div class="num">{get_dates("environment", e)}</div><div class="label">{e} ({env_counter.get(e, 0)} papers)</div></div>'
        for e in ENVIRONMENT_ORDER
    )

    at_donut_data = js(
        [ys["at_data"].get(y, [0] * len(AGENT_TYPE_ORDER)) for y in ys["years"]]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Agentic VR Research - Graph Analysis</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-datalabels@2.2.0/dist/chartjs-plugin-datalabels.min.js"></script>
<script src="https://d3js.org/d3.v7.min.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ background: #0f1117; color: #e1e4e8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 24px; }}
h1 {{ font-size: 1.8rem; margin-bottom: 8px; color: #f0f6fc; }}
h2 {{ font-size: 1.2rem; margin: 24px 0 12px; color: #79c0ff; }}
h3 {{ font-size: 1rem; margin: 16px 0 8px; color: #79c0ff; }}
p {{ color: #8b949e; margin-bottom: 16px; }}
.stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; margin-bottom: 24px; }}
.stat-card {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 16px; }}
.stat-card .num {{ font-size: 1.6rem; font-weight: 700; color: #58a6ff; }}
.stat-card .label {{ font-size: 0.85rem; color: #8b949e; margin-top: 4px; }}
.metrics-row {{ display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 24px; }}
.metric-card {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 12px 16px; flex: 1; min-width: 140px; }}
.metric-card .num {{ font-size: 1.4rem; font-weight: 700; color: #58a6ff; }}
.metric-card .label {{ font-size: 0.78rem; color: #8b949e; margin-top: 2px; }}
.chart-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }}
.chart-row-3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-bottom: 20px; }}
.chart-row-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-bottom: 20px; }}
.chart-box {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 16px; overflow: hidden; }}
.chart-box.full {{ grid-column: 1 / -1; }}
canvas {{ max-height: 400px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
th {{ text-align: left; padding: 8px 10px; border-bottom: 2px solid #30363d; color: #79c0ff; font-weight: 600; }}
td {{ padding: 7px 10px; border-bottom: 1px solid #21262d; }}
tr:hover td {{ background: #1c2128; }}
a {{ color: #58a6ff; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.legend {{ display: flex; gap: 16px; flex-wrap: wrap; margin: 8px 0; font-size: 0.8rem; }}
.legend-item {{ display: flex; align-items: center; gap: 6px; }}
.legend-dot {{ width: 10px; height: 10px; border-radius: 50%; display: inline-block; }}
#forceGraph {{ width: 100%; height: 550px; background: #0d1117; border-radius: 6px; cursor: grab; }}
#forceGraph:active {{ cursor: grabbing; }}
.tooltip {{ position: absolute; background: #1c2128; border: 1px solid #30363d; border-radius: 6px; padding: 8px 12px; font-size: 0.8rem; pointer-events: none; color: #e1e4e8; max-width: 300px; z-index: 100; }}
.filter-bar {{ display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; padding: 12px 16px; background: #161b22; border: 1px solid #30363d; border-radius: 8px; }}
.filter-bar label {{ color: #8b949e; font-size: 0.85rem; }}
.filter-bar select {{ background: #0d1117; color: #e1e4e8; border: 1px solid #30363d; border-radius: 4px; padding: 4px 8px; font-size: 0.85rem; }}
@media (max-width: 768px) {{ .chart-row, .chart-row-3, .chart-row-4 {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>

<h1>Agentic VR Research Papers</h1>
<p>Interactive analysis of {total} papers on agentic AI in virtual reality, game engines, and 3D environments</p>

<div class="filter-bar">
  <label>Agent Type:
    <select id="filterAt"><option value="all">All</option>
      {"".join(f'<option value="{a}">{a}</option>' for a in AGENT_TYPE_ORDER)}
    </select>
  </label>
  <label>Environment:
    <select id="filterEnv"><option value="all">All</option>
      {"".join(f'<option value="{e}">{e}</option>' for e in ENVIRONMENT_ORDER)}
    </select>
  </label>
  <label>Capability:
    <select id="filterCap"><option value="all">All</option>
      {"".join(f'<option value="{c}">{c}</option>' for c in CAPABILITY_ORDER)}
    </select>
  </label>
  <button onclick="applyFilter()" style="background:#58a6ff;color:#0d1117;border:none;border-radius:4px;padding:4px 12px;cursor:pointer;font-size:0.85rem;">Filter</button>
  <button onclick="resetFilter()" style="background:#30363d;color:#e1e4e8;border:none;border-radius:4px;padding:4px 12px;cursor:pointer;font-size:0.85rem;">Reset</button>
  <span id="filterStatus" style="color:#8b949e;font-size:0.8rem;align-self:center;"></span>
</div>

<h2>Overview</h2>
<div class="stats-grid">
  <div class="stat-card"><div class="num">{total}</div><div class="label">Total Papers</div></div>
  {"".join(f'<div class="stat-card"><div class="num">{at_counter.get(a, 0)}</div><div class="label">{a}</div></div>' for a in AGENT_TYPE_ORDER)}
</div>

<div class="stats-grid">
  {"".join(f'<div class="stat-card"><div class="num">{env_counter.get(e, 0)}</div><div class="label">{e}</div></div>' for e in ENVIRONMENT_ORDER)}
</div>

<div class="stats-grid">
  {"".join(f'<div class="stat-card"><div class="num">{cap_counter.get(c, 0)}</div><div class="label">{c}</div></div>' for c in CAPABILITY_ORDER)}
</div>

<h2>Graph Network Metrics</h2>
<div class="metrics-row">
  <div class="metric-card"><div class="num">{num_nodes}</div><div class="label">Graph Nodes</div></div>
  <div class="metric-card"><div class="num">{num_edges}</div><div class="label">Graph Edges</div></div>
  <div class="metric-card"><div class="num">{num_edges / (num_nodes * (num_nodes - 1) / 2) if num_nodes > 1 else 0:.6f}</div><div class="label">Graph Density</div></div>
  <div class="metric-card"><div class="num">{sum(n["degree"] for n in graph_nodes) / num_nodes:.1f}</div><div class="label">Avg Degree</div></div>
</div>

<h2>Paper Relationship Graph</h2>
<div class="chart-box full">
<div class="legend">
  {"".join(f'<span class="legend-item"><span class="legend-dot" style="background:{AGENT_TYPE_COLORS[a]}"></span> {a}</span>' for a in AGENT_TYPE_ORDER)}
  <span style="color:#8b949e; margin-left: 12px;">Node size = degree centrality | Click node for paper</span>
</div>
<svg id="forceGraph"></svg>
<div id="tooltip" class="tooltip" style="display:none"></div>
</div>

<h2>Agent Type x Environment Heatmap</h2>
<div class="chart-box full" style="max-width: 600px;">
<canvas id="heatmapAEChart"></canvas>
</div>

<h2>Agent Type x Capability Heatmap</h2>
<div class="chart-box full" style="max-width: 700px;">
<canvas id="heatmapACChart"></canvas>
</div>

<div class="chart-row">
  <div class="chart-box"><canvas id="atChart"></canvas></div>
  <div class="chart-box"><canvas id="envChart"></canvas></div>
</div>
<div class="chart-row">
  <div class="chart-box"><canvas id="capChart"></canvas></div>
  <div class="chart-box"><canvas id="yearChart"></canvas></div>
</div>

<h2>Publication Timeline</h2>
<div class="chart-box full"><canvas id="timelineChart"></canvas></div>

<h2>Cumulative Publications by Agent Type</h2>
<div class="chart-box full"><canvas id="cumulativeChart"></canvas></div>

<h2>Agent Type Mix by Year</h2>
<div class="chart-box full"><div id="yearMixGrid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;"></div></div>

<h2>Date Ranges by Agent Type</h2>
<div class="stats-grid">{date_ranges_at}</div>

<h2>Date Ranges by Environment</h2>
<div class="stats-grid">{date_ranges_env}</div>

<h2>15 Most Recent Papers</h2>
<table>
<thead><tr><th>Date</th><th>Title</th><th>Agent Type</th><th>Environment</th><th>Capability</th></tr></thead>
<tbody>{recent_papers_rows}</tbody>
</table>

<script>
// ── Data ──────────────────────────────────────────────────────────
const agentTypeOrder = {js(AGENT_TYPE_ORDER)};
const environmentOrder = {js(ENVIRONMENT_ORDER)};
const capabilityOrder = {js(CAPABILITY_ORDER)};
const agentTypeColors = {js(AGENT_TYPE_COLORS)};
const environmentColors = {js(ENVIRONMENT_COLORS)};
const capabilityColors = {js(CAPABILITY_COLORS)};

const atValues = {js(at_vals)};
const envValues = {js(env_vals)};
const capValues = {js(cap_vals)};
const atColorList = {js(at_colors)};
const envColorList = {js(env_colors_list)};
const capColorList = {js(cap_colors_list)};

const tlLabels = {js(tl["labels"])};
const atSeries = {js({k: v for k, v in tl["at_series"].items()})};
const envSeries = {js({k: v for k, v in tl["env_series"].items()})};
const capSeries = {js({k: v for k, v in tl["cap_series"].items()})};
const tlTotal = {js(tl["total"])};
const cumTotal = {js(tl["cum_total"])};
const cumAt = {js({k: v for k, v in tl["cum_at"].items()})};

const atEnvHeat = {js(at_env_heat)};
const atCapHeat = {js(at_cap_heat)};

const yearLabels = {js(ys["years"])};
const yearValues = {js(ys["totals"])};
const yearDonutData = {at_donut_data};

const graphNodes = {js(graph_nodes)};
const graphEdges = {js(graph_edges)};

const allPapers = {js([{"title": e.get("title", ""), "at": e.get("agent_type", ""), "env": e.get("environment", ""), "cap": e.get("capability", ""), "date": e.get("date", ""), "url": e.get("url", "")} for e in entries])};

// ── Filtering ─────────────────────────────────────────────────────
function applyFilter() {{
  const at = document.getElementById('filterAt').value;
  const env = document.getElementById('filterEnv').value;
  const cap = document.getElementById('filterCap').value;
  let filtered = allPapers.filter(p =>
    (at === 'all' || p.at === at) &&
    (env === 'all' || p.env === env) &&
    (cap === 'all' || p.cap === cap)
  );
  document.getElementById('filterStatus').textContent = filtered.length + '/' + allPapers.length + ' papers shown';

  // Update graph visibility
  const visibleIds = new Set();
  const allTitles = allPapers.map(p => p.title);
  filtered.forEach(p => {{
    const idx = allTitles.indexOf(p.title);
    if (idx >= 0) visibleIds.add(idx);
  }});
  d3.selectAll('#forceGraph circle').attr('opacity', d => visibleIds.has(d.id) ? 0.8 : 0.08);
  d3.selectAll('#forceGraph line').attr('opacity', d => (visibleIds.has(d.source.id || d.source) && visibleIds.has(d.target.id || d.target)) ? 0.2 : 0.02);
}}

function resetFilter() {{
  document.getElementById('filterAt').value = 'all';
  document.getElementById('filterEnv').value = 'all';
  document.getElementById('filterCap').value = 'all';
  document.getElementById('filterStatus').textContent = '';
  d3.selectAll('#forceGraph circle').attr('opacity', 0.8);
  d3.selectAll('#forceGraph line').attr('opacity', d => 0.15 + (d.strength || 0.3) * 0.5);
}}

// ── Force-directed graph ──────────────────────────────────────────
const width = document.getElementById('forceGraph').clientWidth;
const height = 550;
const svg = d3.select('#forceGraph').attr('viewBox', [0, 0, width, height]);
const g = svg.append('g');
svg.call(d3.zoom().scaleExtent([0.3, 4]).on('zoom', (event) => g.attr('transform', event.transform)));
const tooltip = d3.select('#tooltip');

const sim = d3.forceSimulation(graphNodes)
  .force('link', d3.forceLink(graphEdges).id(d => d.id).distance(60).strength(d => d.strength || 0.3))
  .force('charge', d3.forceManyBody().strength(-25))
  .force('center', d3.forceCenter(width/2, height/2))
  .force('collision', d3.forceCollide().radius(d => 3 + (d.normDegree || 0) * 10));

const link = g.append('g').selectAll('line').data(graphEdges).join('line')
  .attr('stroke', '#30363d').attr('stroke-width', d => 0.3 + (d.strength || 0.3) * 0.8)
  .attr('stroke-opacity', d => 0.15 + (d.strength || 0.3) * 0.5);

const node = g.append('g').selectAll('circle').data(graphNodes).join('circle')
  .attr('r', d => 3 + (d.normDegree || 0) * 10)
  .attr('fill', d => agentTypeColors[d.at] || '#8b949e')
  .attr('stroke', '#0d1117').attr('stroke-width', 1).attr('opacity', 0.8)
  .call(d3.drag()
    .on('start', (event, d) => {{ if (!event.active) sim.alphaTarget(0.3).restart(); d.fx = d.x; d.fy = d.y; }})
    .on('drag', (event, d) => {{ d.fx = event.x; d.fy = event.y; }})
    .on('end', (event, d) => {{ if (!event.active) sim.alphaTarget(0); d.fx = null; d.fy = null; }}))
  .on('mouseover', (event, d) => {{
    tooltip.style('display', 'block')
      .html('<strong>' + d.title + '</strong><br>Agent: ' + d.at + ' | Env: ' + d.env + ' | Cap: ' + d.cap + '<br>Year: ' + d.year + ' | Degree: ' + d.degree)
      .style('left', (event.pageX + 12) + 'px').style('top', (event.pageY - 10) + 'px');
  }})
  .on('mouseout', () => tooltip.style('display', 'none'))
  .on('click', (event, d) => {{ if (d.url) window.open(d.url, '_blank'); }});

sim.on('tick', () => {{
  link.attr('x1', d => d.source.x).attr('y1', d => d.source.y).attr('x2', d => d.target.x).attr('y2', d => d.target.y);
  node.attr('cx', d => d.x).attr('cy', d => d.y);
}});

// ── Heatmaps ───────────────────────────────────────────────────────
function drawHeatmap(canvasId, rowLabels, colLabels, data, rowColors) {{
  const ctx = document.getElementById(canvasId).getContext('2d');
  const cellW = 90, cellH = 45, pad = 2;
  const rows = rowLabels.length, cols = colLabels.length;
  const w = cellW * cols + 130, h = cellH * rows + 60;
  ctx.canvas.width = w; ctx.canvas.height = h;
  const maxVal = Math.max(...data.flat(), 1);
  ctx.fillStyle = '#8b949e'; ctx.font = '12px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  for (let j = 0; j < cols; j++) ctx.fillText(colLabels[j], 130 + j * cellW + cellW/2, 20);
  ctx.textAlign = 'right';
  for (let i = 0; i < rows; i++) {{
    ctx.fillStyle = rowColors[i];
    ctx.fillRect(2, 50 + i * cellH + 5, 8, cellH - 10);
    ctx.fillStyle = '#e1e4e8'; ctx.font = '12px sans-serif';
    ctx.fillText(rowLabels[i], 120, 50 + i * cellH + cellH/2);
  }}
  for (let i = 0; i < rows; i++) {{
    for (let j = 0; j < cols; j++) {{
      const v = data[i][j];
      const frac = maxVal > 0 ? v / maxVal : 0;
      const r = Math.round(15 + frac * 50);
      const g = Math.round(70 + frac * 120);
      const b = Math.round(140 + frac * 115);
      ctx.fillStyle = 'rgb('+r+','+g+','+b+')';
      ctx.fillRect(130 + j * cellW + pad, 45 + i * cellH + pad, cellW - pad*2, cellH - pad*2);
      ctx.fillStyle = '#e1e4e8'; ctx.font = 'bold 15px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(v, 130 + j * cellW + cellW/2, 45 + i * cellH + cellH/2);
    }}
  }}
}}
drawHeatmap('heatmapAEChart', agentTypeOrder, environmentOrder, atEnvHeat, atColorList);
drawHeatmap('heatmapACChart', agentTypeOrder, capabilityOrder, atCapHeat, atColorList);

// ── Bar Charts ─────────────────────────────────────────────────────
const defaultBarOpts = {{ responsive: true, plugins: {{ legend: {{ display: false }} }},
  scales: {{ x: {{ ticks: {{ color: '#8b949e' }}, grid: {{ color: '#21262d' }} }},
             y: {{ beginAtZero: true, ticks: {{ stepSize: 1, color: '#8b949e' }}, grid: {{ color: '#21262d' }} }} }} }};

new Chart(document.getElementById('atChart'), {{
  type: 'bar', data: {{ labels: agentTypeOrder, datasets: [{{ label: 'Papers', data: atValues, backgroundColor: atColorList, borderRadius: 4 }}] }},
  options: defaultBarOpts
}});
new Chart(document.getElementById('envChart'), {{
  type: 'bar', data: {{ labels: environmentOrder, datasets: [{{ label: 'Papers', data: envValues, backgroundColor: envColorList, borderRadius: 4 }}] }},
  options: defaultBarOpts
}});
new Chart(document.getElementById('capChart'), {{
  type: 'bar', data: {{ labels: capabilityOrder, datasets: [{{ label: 'Papers', data: capValues, backgroundColor: capColorList, borderRadius: 4 }}] }},
  options: defaultBarOpts
}});
new Chart(document.getElementById('yearChart'), {{
  type: 'bar', data: {{ labels: yearLabels, datasets: [{{ label: 'Papers', data: yearValues, backgroundColor: '#58a6ff', borderRadius: 4 }}] }},
  options: defaultBarOpts
}});

// ── Timeline ──────────────────────────────────────────────────────
const tlDatasets = agentTypeOrder.map((at, i) => ({{
  label: at, data: atSeries[at],
  borderColor: atColorList[i], backgroundColor: atColorList[i].replace(')', ',0.1)').replace('rgb', 'rgba'),
  fill: true, tension: 0.3, pointRadius: 2
}}));
tlDatasets.push({{ label: 'Total', data: tlTotal, borderColor: '#7ee787', borderDash: [6,3], borderWidth: 2, pointRadius: 0, fill: false }});

new Chart(document.getElementById('timelineChart'), {{
  type: 'line', data: {{ labels: tlLabels, datasets: tlDatasets }},
  options: {{ responsive: true, interaction: {{ mode: 'index', intersect: false }},
    plugins: {{ legend: {{ labels: {{ color: '#8b949e' }} }} }},
    scales: {{ x: {{ ticks: {{ color: '#8b949e', maxTicksLimit: 25 }}, grid: {{ color: '#21262d' }} }},
               y: {{ beginAtZero: true, ticks: {{ stepSize: 1, color: '#8b949e' }}, grid: {{ color: '#21262d' }} }} }} }}
}});

// ── Cumulative ─────────────────────────────────────────────────────
const cumDatasets = agentTypeOrder.map((at, i) => ({{
  label: at, data: cumAt[at],
  borderColor: atColorList[i], backgroundColor: atColorList[i].replace(')', ',0.05)').replace('rgb', 'rgba'),
  fill: true, tension: 0.3, pointRadius: 1
}}));
cumDatasets.push({{ label: 'Total', data: cumTotal, borderColor: '#7ee787', backgroundColor: 'rgba(126,231,135,0.05)', fill: true, tension: 0.3, pointRadius: 1, borderWidth: 2 }});

new Chart(document.getElementById('cumulativeChart'), {{
  type: 'line', data: {{ labels: tlLabels, datasets: cumDatasets }},
  options: {{ responsive: true, interaction: {{ mode: 'index', intersect: false }},
    plugins: {{ legend: {{ labels: {{ color: '#8b949e' }} }} }},
    scales: {{ x: {{ ticks: {{ color: '#8b949e', maxTicksLimit: 25 }}, grid: {{ color: '#21262d' }} }},
               y: {{ beginAtZero: true, ticks: {{ stepSize: 5, color: '#8b949e' }}, grid: {{ color: '#21262d' }} }} }} }}
}});

// ── Year Mix Donuts ────────────────────────────────────────────────
const yearMixGrid = document.getElementById('yearMixGrid');
yearLabels.forEach((year, yi) => {{
  const box = document.createElement('div');
  box.style.cssText = 'background:#161b22; border:1px solid #30363d; border-radius:8px; padding:8px; text-align:center;';
  const canvas = document.createElement('canvas');
  canvas.id = 'donut-' + year;
  canvas.style.cssText = 'max-height:160px;';
  box.appendChild(canvas);
  const label = document.createElement('div');
  label.style.cssText = 'color:#8b949e; font-size:0.8rem; margin-top:4px;';
  label.textContent = year + ' (' + yearDonutData[yi].reduce((a,b) => a+b, 0) + ')';
  box.appendChild(label);
  yearMixGrid.appendChild(box);

  new Chart(canvas, {{
    type: 'doughnut',
    data: {{ labels: agentTypeOrder, datasets: [{{ data: yearDonutData[yi], backgroundColor: atColorList, borderWidth: 1, borderColor: '#0f1117' }}] }},
    options: {{ responsive: true, cutout: '55%', plugins: {{ legend: {{ display: false }}, tooltip: {{ callbacks: {{ label: ctx => ctx.label + ': ' + ctx.raw }} }} }} }}
  }});
}});
</script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(
        description="Generate docs/graph_analysis.html with interactive charts"
    )
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help="Output HTML file path (default: docs/graph_analysis.html)",
    )
    parser.add_argument(
        "--yaml",
        default=None,
        help="Path to papers.yaml (default: papers.yaml in repo root)",
    )
    args = parser.parse_args()

    yaml_path = Path(args.yaml) if args.yaml else Path(BASE) / "papers.yaml"
    output_path = (
        Path(args.output)
        if args.output
        else Path(BASE) / "docs" / "graph_analysis.html"
    )

    if not yaml_path.exists():
        print(f"ERROR: {yaml_path} not found", file=sys.stderr)
        sys.exit(1)

    entries = parse_papers(yaml_path)
    print(f"Parsed {len(entries)} papers")

    stats = compute_stats(entries)
    timeline = compute_timeline(stats["pub_dates"])
    heat3d = compute_3d_heatmap(entries)
    year_stats = compute_year_stats(stats["pub_dates"])
    graph_nodes, graph_edges, node_degree, max_degree = build_graph_data(entries)

    print(
        f"Graph: {len(graph_nodes)} nodes, {len(graph_edges)} edges",
    )

    html = build_html(
        entries,
        stats,
        timeline,
        heat3d,
        year_stats,
        graph_nodes,
        graph_edges,
        max_degree,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"Wrote {output_path} ({len(html)} bytes)")


if __name__ == "__main__":
    main()
