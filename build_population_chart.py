#!/usr/bin/env python3
"""Build an interactive, filterable line chart of city populations by period.

Reads research/city_population_by_period_explained.csv and writes
city_population_chart.html next to this script. Open the HTML in any browser.

Interactions:
  * Click a legend entry -> isolate that city and open its dossier in the right column.
  * Compare checkboxes (left column) -> show several cities at once.
  * Click a data point -> pin its note in the card below until another point is clicked.
  * No floating hover tooltip; range bars, log/linear axis and bulk show/hide remain.
"""
import csv
import json
import os
import re
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "research", "city_population_by_period_explained.csv")
INDEX = os.path.join(BASE, "research", "cities", "INDEX.md")
CITIES_DIR = os.path.join(BASE, "research", "cities")
OUTPUT = os.path.join(BASE, "city_population_chart.html")
PLOTLY_URL = "https://cdn.plot.ly/plotly-2.35.2.min.js"
MARKED_URL = "https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"


def read_data():
    with open(SOURCE, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    header = rows[0]
    period_cols = []
    i = 2
    while i + 1 < len(header) and header[i + 1] == header[i] + "_note":
        period_cols.append((i, header[i]))
        i += 2
    anchors = []
    for _, col in period_cols:
        label, era = col.rsplit("_", 1)
        year = int(label)
        anchors.append({"year": year if era == "CE" else -year,
                        "label": f"{label} {era}",
                        "col": col})
    anchors.sort(key=lambda a: a["year"])

    cities = []
    for row in rows[1:]:
        if not row or not row[0]:
            continue
        city, country = row[0], row[1]
        xs, ys, lows, highs, labels, ranges, notes, flags = [], [], [], [], [], [], [], []
        for a in anchors:
            i = next((i for i, c in period_cols if c == a["col"]), None)
            raw = row[i] if i is not None else ""
            note = row[i + 1] if i is not None and i + 1 < len(row) else ""
            if not raw or not re.fullmatch(r"~?\d+-\d+", raw):
                continue
            interpolated = raw.startswith("~")
            lo, hi = (int(v) for v in raw.lstrip("~").split("-"))
            xs.append(a["year"])
            ys.append((lo + hi) // 2)
            lows.append(ys[-1] - lo)
            highs.append(hi - ys[-1])
            labels.append(a["label"])
            ranges.append(raw.lstrip("~"))
            notes.append(note)
            flags.append("interpolated" if interpolated else "ranked")
        if xs:
            cities.append({"city": city, "country": country, "x": xs, "y": ys,
                           "low": lows, "high": highs, "labels": labels, "ranges": ranges,
                           "notes": notes, "flags": flags})
    return anchors, cities


def dossiers():
    """Map every canonical city name to its Markdown dossier via INDEX.md links."""
    with open(INDEX, encoding="utf-8") as fh:
        index = fh.read()
    out = {}
    for name, filename in re.findall(r"\[([^\]]+)\]\(([^)]+\.md)\)", index):
        path = os.path.join(CITIES_DIR, os.path.basename(filename))
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                out[name] = fh.read()
    return out


def embed_url(url):
    """Inline a JS library so the HTML stays self-contained; fall back to a script tag."""
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return "<script>" + resp.read().decode("utf-8") + "</script>"
    except Exception:
        return f'<script src="{url}"></script>'


HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>City population by period — interactive chart</title>
__PLOTLY__
__MARKED__
<style>
  :root {
    --paper: #f2e7d0;
    --paper-light: #fbf5e6;
    --paper-mid: #f7edd8;
    --paper-dark: #e6d5b3;
    --ink: #43331f;
    --ink-soft: #6e5a3e;
    --line: #d6c19b;
    --accent: #8a5a2b;
    --accent-soft: #efe0c4;
  }
  html, body { height: 100%; }
  body { margin: 0; display: flex; flex-direction: column; overflow: hidden;
         font-family: Georgia, 'Times New Roman', serif;
         color: var(--ink);
         background: radial-gradient(circle at 18% 0%, #fbf4e2 0%, var(--paper) 65%); }
  .top { flex-shrink: 0; padding: 14px 20px 8px; }
  h1 { font-size: 21px; margin: 0 0 4px; color: var(--accent); letter-spacing: .2px; }
  p.sub { margin: 0 0 10px; color: var(--ink-soft); font-size: 12px; }
  .controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  input, select, button { font: inherit; padding: 5px 9px; border: 1px solid var(--line);
                          border-radius: 5px; background: var(--paper-light); color: var(--ink); }
  button { cursor: pointer; }
  button:hover { background: var(--accent-soft); border-color: var(--accent); }
  .hint { font-size: 12px; color: var(--ink-soft); }
  .main { flex: 1; min-height: 0; display: grid; gap: 12px;
          grid-template-columns: minmax(0, 1fr) min(34vw, 440px);
          padding: 0 20px 14px; }
  .main.compare { grid-template-columns: 250px minmax(0, 1fr) min(34vw, 440px); }
  .col { display: flex; flex-direction: column; min-width: 0; min-height: 0;
         background: var(--paper-light); border: 1px solid var(--line);
         border-radius: 8px; overflow: hidden; }
  #compareCol { display: none; }
  .main.compare #compareCol { display: flex; }
  .chart-col { display: flex; flex-direction: column; min-height: 0; border: none;
               background: transparent; overflow: hidden; }
  #chartWrap { flex: 1; min-height: 0; position: relative; }
  #chart { width: 100%; height: 100% !important; }
  #chart .hoverlayer { display: none !important; }
  #hovercard { flex-shrink: 0; max-height: 150px; overflow: auto; margin-top: 10px;
               padding: 10px 14px; background: var(--paper-light); border: 1px solid var(--line);
               border-left: 4px solid var(--accent); border-radius: 8px; }
  .hc-empty { color: var(--ink-soft); font-size: 12px; }
  .hc-title { font-weight: 600; font-size: 13px; margin-bottom: 3px; color: var(--accent); }
  .hc-meta { color: var(--ink-soft); font-size: 11px; margin-bottom: 5px; }
  .hc-badge { display: inline-block; margin-left: 8px; padding: 1px 6px; border-radius: 4px;
              background: var(--accent-soft); color: var(--ink); font-size: 10px; }
  .hc-note { font-size: 12px; line-height: 1.4; }
  .col-head { display: flex; justify-content: space-between; align-items: center;
              padding: 10px 12px; border-bottom: 1px solid var(--line); font-weight: 600;
              font-size: 13px; flex-shrink: 0; color: var(--accent); }
  .col-head button { border: none; font-size: 18px; line-height: 1; padding: 0 4px; }
  .col-actions { display: flex; gap: 6px; padding: 8px 12px;
                 border-bottom: 1px solid var(--line); flex-shrink: 0; align-items: center; }
  .col input[type=search], .col select { margin: 8px 12px 2px; }
  .city-list { overflow: auto; flex: 1; padding: 2px 8px 12px; }
  .city-row { display: flex; align-items: center; gap: 6px; padding: 3px 4px; border-radius: 4px; }
  .city-row:hover { background: var(--accent-soft); }
  .city-name { flex: 1; text-align: left; border: none; background: none;
               padding: 2px 0; font-size: 12px; color: var(--ink); }
  .doc-body { overflow: auto; flex: 1; padding: 10px 14px 24px; font-size: 12px; line-height: 1.45;
              background: var(--paper-mid); }
  .doc-body h1 { font-size: 17px; margin: 4px 0 10px; color: var(--accent); }
  .doc-body h2 { font-size: 14px; margin: 14px 0 5px; color: var(--accent); }
  .doc-body table { border-collapse: collapse; width: 100%; margin: 6px 0; }
  .doc-body td, .doc-body th { border: 1px solid var(--line); padding: 3px 5px; }
  .doc-body a { color: var(--accent); }
  .doc-body code { background: var(--paper-dark); padding: 1px 4px; border-radius: 3px; }
</style>
</head>
<body>
<div class="top">
  <h1>City population by period</h1>
  <p class="sub">__SPAN__ · midpoint of each published range. Click a legend city to isolate it and read its dossier on the right; click a point to pin its note below.</p>
  <div class="controls">
    <button id="compareToggle">Compare cities (<span id="selCount">0</span>)</button>
    <button id="showAll">Show all</button>
    <button id="hideAll">Hide all</button>
    <button id="showRanges">Show ranges</button>
    <button id="hideRanges">Hide ranges</button>
    <button id="logY">Linear scale</button>
    <span id="count" class="hint"></span>
  </div>
</div>

<div class="main" id="main">
  <section id="compareCol" class="col">
    <div class="col-head"><span>Compare cities</span><button id="closeCompare" title="Close">×</button></div>
    <input id="citySearch" type="search" placeholder="Find a city…">
    <select id="country"><option value="">All countries</option></select>
    <div class="col-actions">
      <button id="cmpAll">Check all</button>
      <button id="cmpNone">Clear</button>
      <span id="cmpCount" class="hint"></span>
    </div>
    <div id="cityList" class="city-list"></div>
  </section>

  <section class="chart-col">
    <div id="chartWrap"><div id="chart"></div></div>
    <div id="hovercard" class="hovercard"><div class="hc-empty">Click a data point to show its range and source note here. It stays until you click another point.</div></div>
  </section>

  <section id="dossierCol" class="col">
    <div class="col-head"><span id="dossierTitle">City dossier</span><button id="closeDossier" title="Clear">×</button></div>
    <div class="col-actions">
      <button id="panelToggleLine">Hide line</button>
      <button id="panelCompare">Compare</button>
    </div>
    <article id="dossierBody" class="doc-body"><div class="hc-empty">Click a city in the legend to open its dossier here.</div></article>
  </section>
</div>

<script>
const DATA = __DATA__;
const DOSSIERS = __DOSSIERS__;
const gd = document.getElementById('chart');
const chartWrap = document.getElementById('chartWrap');
const mainEl = document.getElementById('main');
const traces = DATA.cities.map(c => ({
  type: 'scatter', mode: 'lines+markers', name: c.city,
  x: c.x, y: c.y,
  text: c.notes,
  hovertemplate: '%{text}<extra>' + c.city + '</extra>',
  error_y: { type: 'data', symmetric: false,
             array: c.high, arrayminus: c.low, visible: false,
             color: 'rgba(110,80,45,0.35)', thickness: 1 },
  marker: { size: 5 }, line: { width: 2 },
  customdata: c.country
}));
const shown = DATA.anchors.filter((a, i) => i % 2 === 0 || i === DATA.anchors.length - 1);
const EARTH = ['#8b4513', '#2f6b5f', '#b07d2b', '#7a3e5d', '#556b2f', '#a0522d',
               '#4f6180', '#8c6d3f', '#6b4c8a', '#3f7d6e', '#a85845', '#5d6b3a'];
const layout = {
  font: {family: 'Georgia, Times New Roman, serif', color: '#4b3a28', size: 11},
  colorway: EARTH,
  title: { text: 'Estimated urban population, ' + DATA.anchors[0].label + ' – '
                + DATA.anchors[DATA.anchors.length - 1].label,
           font: {size: 14, color: '#6f4724'} },
  xaxis: { title: 'Year', tickvals: shown.map(a => a.year),
           ticktext: shown.map(a => a.label), tickangle: -60,
           tickfont: {size: 9, color: '#5d4a33'}, gridcolor: '#dfd0ad',
           zerolinecolor: '#c9b58e', linecolor: '#9c8763' },
  yaxis: { title: 'Population (range midpoint)', gridcolor: '#dfd0ad',
           tickfont: {color: '#5d4a33'}, linecolor: '#9c8763',
           type: 'log', tickvals: [10000, 100000, 1000000, 10000000, 50000000],
           ticktext: ['10k', '100k', '1M', '10M', '50M'] },
  hovermode: 'closest',
  legend: { title: { text: 'Cities', font: {size: 11, color: '#6f4724'} },
            font: {size: 9, color: '#4b3a28'}, orientation: 'v', x: 1.02, y: 1,
            bgcolor: 'rgba(251,245,230,0.85)', bordercolor: '#d6c19b', borderwidth: 1 },
  margin: { l: 66, r: 205, t: 50, b: 95 },
  height: Math.max(320, chartWrap.clientHeight || 600),
  plot_bgcolor: '#f9f1de', paper_bgcolor: '#f2e7d0',
  template: 'plotly_white'
};
Plotly.newPlot('chart', traces, layout, {responsive: true, displaylogo: false});

// keep the plot exactly inside its column, card always visible below it
let lastW = 0, lastH = 0;
function fitChart() {
  const w = chartWrap.clientWidth, h = chartWrap.clientHeight;
  if (w > 0 && h > 0 && (w !== lastW || h !== lastH)) {
    lastW = w; lastH = h;
    const step = w < 650 ? 3 : 2;
    const ticks = DATA.anchors.filter((a, i) => i % step === 0 || i === DATA.anchors.length - 1);
    Plotly.relayout('chart', {width: w, height: h,
      'xaxis.tickvals': ticks.map(a => a.year),
      'xaxis.ticktext': ticks.map(a => a.label)});
  }
}
fitChart();
new ResizeObserver(fitChart).observe(chartWrap);

// ---- shared state: checked cities are exactly the visible lines --------------------
const names = DATA.cities.map(c => c.city);
const selected = new Set(names);
const countEl = document.getElementById('count');
const selCount = document.getElementById('selCount');
const cmpCount = document.getElementById('cmpCount');
let currentDossier = null;
function applyVisibility() {
  Plotly.restyle('chart', {visible: names.map(n => selected.has(n))},
                 traces.map((_, i) => i));
  countEl.textContent = selected.size + ' of ' + traces.length + ' cities shown';
  selCount.textContent = selected.size;
  cmpCount.textContent = selected.size + ' / ' + names.length;
  document.querySelectorAll('.city-row input').forEach(cb => {
    cb.checked = selected.has(cb.dataset.name);
  });
  const btn = document.getElementById('panelToggleLine');
  if (currentDossier) btn.textContent = selected.has(currentDossier) ? 'Hide line' : 'Show line';
}

// ---- compare column: checkboxes for multi-line comparison --------------------------
const cityList = document.getElementById('cityList');
DATA.cities.forEach(c => {
  const row = document.createElement('div');
  row.className = 'city-row';
  row.dataset.city = c.city;
  row.dataset.country = c.country;
  const cb = document.createElement('input');
  cb.type = 'checkbox'; cb.checked = true; cb.dataset.name = c.city;
  cb.addEventListener('change', () => {
    if (cb.checked) selected.add(c.city); else selected.delete(c.city);
    applyVisibility();
  });
  const label = document.createElement('button');
  label.className = 'city-name';
  label.textContent = c.city + ' · ' + c.country;
  label.title = 'Open dossier for ' + c.city;
  label.addEventListener('click', () => openDossier(c.city));
  row.append(cb, label);
  cityList.appendChild(row);
});
function filterList() {
  const q = document.getElementById('citySearch').value.trim().toLowerCase();
  const country = document.getElementById('country').value;
  document.querySelectorAll('.city-row').forEach(row => {
    row.hidden = !( (!q || row.dataset.city.toLowerCase().includes(q))
                    && (!country || row.dataset.country === country) );
  });
}
document.getElementById('country').innerHTML +=
  [...new Set(DATA.cities.map(c => c.country))].sort()
    .map(c => '<option value="' + c.replace(/"/g, '&quot;') + '">' + c + '</option>').join('');
document.getElementById('citySearch').addEventListener('input', filterList);
document.getElementById('country').addEventListener('change', filterList);
document.getElementById('compareToggle').addEventListener('click', () => {
  mainEl.classList.toggle('compare');
});
document.getElementById('closeCompare').addEventListener('click', () => {
  mainEl.classList.remove('compare');
});
document.getElementById('cmpAll').addEventListener('click', () => {
  names.forEach(n => selected.add(n)); applyVisibility();
});
document.getElementById('cmpNone').addEventListener('click', () => {
  selected.clear(); applyVisibility();
});

// ---- dossier column ---------------------------------------------------------------
function openDossier(name) {
  currentDossier = name;
  document.getElementById('dossierTitle').textContent = name;
  const md = DOSSIERS[name];
  document.getElementById('dossierBody').innerHTML = md
    ? marked.parse(md, {breaks: true})
    : '<p>No dossier is available for ' + name + '.</p>';
  document.getElementById('panelToggleLine').textContent =
    selected.has(name) ? 'Hide line' : 'Show line';
}
function closeDossier() {
  currentDossier = null;
  document.getElementById('dossierTitle').textContent = 'City dossier';
  document.getElementById('dossierBody').innerHTML =
    '<div class="hc-empty">Click a city in the legend to open its dossier here.</div>';
}
document.getElementById('closeDossier').addEventListener('click', closeDossier);
document.getElementById('panelCompare').addEventListener('click', () => {
  mainEl.classList.add('compare');
});
document.getElementById('panelToggleLine').addEventListener('click', () => {
  if (!currentDossier) return;
  if (selected.has(currentDossier)) selected.delete(currentDossier);
  else selected.add(currentDossier);
  applyVisibility();
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { mainEl.classList.remove('compare'); closeDossier(); }
});

// ---- legend click isolates one city and opens its dossier --------------------------
gd.on('plotly_legendclick', function (d) {
  const name = gd.data[d.curveNumber] && gd.data[d.curveNumber].name;
  if (!name) return false;
  selected.clear(); selected.add(name);
  applyVisibility();
  openDossier(name);
  return false; // suppress Plotly's default toggle
});

// ---- clicking a point pins its note in the card below ------------------------------
const details = new Map();
DATA.cities.forEach(c => c.x.forEach((x, i) => details.set(c.city + '|' + x, {
  city: c.city, country: c.country, label: c.labels[i], range: c.ranges[i],
  mid: c.y[i], note: c.notes[i], interpolated: c.flags[i] === 'interpolated'
})));
const card = document.getElementById('hovercard');
function showCard(d) {
  card.replaceChildren();
  const title = document.createElement('div');
  title.className = 'hc-title';
  title.textContent = d.city + ' · ' + d.country + ' — ' + d.label;
  const meta = document.createElement('div');
  meta.className = 'hc-meta';
  meta.textContent = 'Range ' + d.range + ' · midpoint ' + d.mid.toLocaleString();
  if (d.interpolated) {
    const badge = document.createElement('span');
    badge.className = 'hc-badge';
    badge.textContent = 'interpolated';
    meta.appendChild(badge);
  }
  const note = document.createElement('div');
  note.className = 'hc-note';
  note.textContent = d.note || 'No source note for this anchor.';
  card.append(title, meta, note);
}
gd.on('plotly_click', function (e) {
  const p = e.points && e.points[0];
  if (!p) return;
  const d = details.get(p.data.name + '|' + p.x);
  if (d) showCard(d);
});

// ---- remaining view controls -------------------------------------------------------
document.getElementById('showAll').addEventListener('click', () => {
  names.forEach(n => selected.add(n)); applyVisibility();
});
document.getElementById('hideAll').addEventListener('click', () => {
  selected.clear(); applyVisibility();
});
document.getElementById('showRanges').addEventListener('click', () =>
  Plotly.restyle('chart', {'error_y.visible': true}, traces.map((_, i) => i)));
document.getElementById('hideRanges').addEventListener('click', () =>
  Plotly.restyle('chart', {'error_y.visible': false}, traces.map((_, i) => i)));
document.getElementById('logY').addEventListener('click', function () {
  const toLog = gd.layout.yaxis.type !== 'log';
  Plotly.relayout('chart', toLog
    ? {'yaxis.type': 'log', 'yaxis.tickvals': [10000, 100000, 1000000, 10000000, 50000000],
       'yaxis.ticktext': ['10k', '100k', '1M', '10M', '50M']}
    : {'yaxis.type': 'linear', 'yaxis.tickvals': null, 'yaxis.ticktext': null});
  this.textContent = toLog ? 'Linear scale' : 'Log scale';
});
applyVisibility();
</script>
</body>
</html>
"""


def main():
    anchors, cities = read_data()
    payload = {"anchors": anchors, "cities": cities}
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    dossier_json = json.dumps(dossiers(), ensure_ascii=False).replace("</", "<\\/")
    span = (f"{len(anchors)} anchors, {anchors[0]['label']} – {anchors[-1]['label']}, "
            f"{len(cities)} cities")
    html = (HTML.replace("__PLOTLY__", embed_url(PLOTLY_URL))
                .replace("__MARKED__", embed_url(MARKED_URL))
                .replace("__DATA__", data_json)
                .replace("__DOSSIERS__", dossier_json)
                .replace("__SPAN__", span))
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"Wrote {OUTPUT} ({len(cities)} cities, {len(anchors)} anchors, "
          f"{os.path.getsize(OUTPUT):,} bytes)")


if __name__ == "__main__":
    main()
