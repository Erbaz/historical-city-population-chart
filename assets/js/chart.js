/* Plotly chart: traces, layout, responsive sizing, ranges and the log toggle. */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  const EARTH = [
    '#8b4513', '#2f6b5f', '#b07d2b', '#7a3e5d', '#556b2f', '#a0522d',
    '#4f6180', '#8c6d3f', '#6b4c8a', '#3f7d6e', '#a85845', '#5d6b3a'
  ];

  const LOG_TICKS = [10000, 100000, 1000000, 10000000, 50000000];
  const LOG_LABELS = ['10k', '100k', '1M', '10M', '50M'];

  function buildLayout(data, wrap) {
    const shown = tickAnchors(data.anchors, 2);
    return {
      font: { family: 'Georgia, Times New Roman, serif', color: '#4b3a28', size: 11 },
      colorway: EARTH,
      title: {
        text: 'Estimated urban population, ' + data.meta.firstLabel + ' – ' + data.meta.lastLabel,
        font: { size: 14, color: '#6f4724' }
      },
      xaxis: {
        title: 'Year',
        tickvals: shown.map(a => a.year),
        ticktext: shown.map(a => a.label),
        tickangle: -60,
        tickfont: { size: 9, color: '#5d4a33' },
        gridcolor: '#dfd0ad',
        zerolinecolor: '#c9b58e',
        linecolor: '#9c8763'
      },
      yaxis: {
        title: 'Population (range midpoint)',
        gridcolor: '#dfd0ad',
        tickfont: { color: '#5d4a33' },
        linecolor: '#9c8763',
        type: 'log',
        tickvals: LOG_TICKS,
        ticktext: LOG_LABELS
      },
      hovermode: 'closest',
      legend: {
        title: { text: 'Cities', font: { size: 11, color: '#6f4724' } },
        font: { size: 9, color: '#4b3a28' },
        orientation: 'v',
        x: 1.02,
        y: 1,
        bgcolor: 'rgba(251,245,230,0.85)',
        bordercolor: '#d6c19b',
        borderwidth: 1
      },
      margin: { l: 66, r: 205, t: 50, b: 95 },
      height: Math.max(320, wrap.clientHeight || 600),
      plot_bgcolor: '#f9f1de',
      paper_bgcolor: '#f2e7d0',
      template: 'plotly_white'
    };
  }

  function tickAnchors(anchors, step) {
    return anchors.filter((a, i) => i % step === 0 || i === anchors.length - 1);
  }

  App.createChart = function (options) {
    const data = options.data;
    const store = options.store;
    const gd = options.gd;
    const wrap = options.wrap;
    const onPick = options.onPick || function () {};

    const traces = data.cities.map(c => ({
      type: 'scatter',
      mode: 'lines+markers',
      name: c.city,
      x: c.x,
      y: c.y,
      text: c.notes,
      hovertemplate: '%{text}<extra>' + c.city + '</extra>',
      error_y: {
        type: 'data',
        symmetric: false,
        array: c.high,
        arrayminus: c.low,
        visible: false,
        color: 'rgba(110,80,45,0.35)',
        thickness: 1
      },
      marker: { size: 5 },
      line: { width: 2 },
      customdata: c.country
    }));

    Plotly.newPlot(gd, traces, buildLayout(data, wrap), {
      responsive: true,
      displaylogo: false
    });

    // Keep the plot exactly inside its column so the card below stays visible.
    let lastW = 0;
    let lastH = 0;
    function fit() {
      const w = wrap.clientWidth;
      const h = wrap.clientHeight;
      if (w <= 0 || h <= 0 || (w === lastW && h === lastH)) return;
      lastW = w;
      lastH = h;
      const ticks = tickAnchors(data.anchors, w < 650 ? 3 : 2);
      Plotly.relayout(gd, {
        width: w,
        height: h,
        'xaxis.tickvals': ticks.map(a => a.year),
        'xaxis.ticktext': ticks.map(a => a.label)
      });
    }
    fit();
    new ResizeObserver(fit).observe(wrap);

    store.subscribe(function (state) {
      Plotly.restyle(gd, { visible: state.names.map(n => state.selected.has(n)) },
        traces.map((_, i) => i));
    });

    // A legend click isolates that city and opens its dossier.
    gd.on('plotly_legendclick', function (event) {
      const trace = gd.data[event.curveNumber];
      if (!trace || !trace.name) return false;
      onPick(trace.name);
      return false; // suppress Plotly's default show/hide toggle
    });

    const indexes = traces.map((_, i) => i);

    return {
      traces: traces,

      setRanges: function (visible) {
        Plotly.restyle(gd, { 'error_y.visible': visible }, indexes);
      },

      isLog: function () {
        return gd.layout.yaxis.type === 'log';
      },

      toggleScale: function () {
        const toLog = gd.layout.yaxis.type !== 'log';
        Plotly.relayout(gd, toLog
          ? {
            'yaxis.type': 'log',
            'yaxis.tickvals': LOG_TICKS,
            'yaxis.ticktext': LOG_LABELS
          }
          : { 'yaxis.type': 'linear', 'yaxis.tickvals': null, 'yaxis.ticktext': null });
        return toLog;
      }
    };
  };
}(window.ChartApp));
