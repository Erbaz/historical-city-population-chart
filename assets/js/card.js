/* Detail card pinned below the chart. It changes only on a data-point click. */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  App.createCard = function (options) {
    const data = options.data;
    const gd = options.gd;
    const card = options.card;

    const details = new Map();
    data.cities.forEach(function (c) {
      c.x.forEach(function (x, i) {
        details.set(c.city + '|' + x, {
          city: c.city,
          country: c.country,
          label: c.labels[i],
          range: c.ranges[i],
          mid: c.y[i],
          note: c.notes[i],
          interpolated: c.flags[i] === 'interpolated'
        });
      });
    });

    function show(detail) {
      card.replaceChildren();

      const title = document.createElement('div');
      title.className = 'hc-title';
      title.textContent = detail.city + ' · ' + detail.country + ' — ' + detail.label;

      const meta = document.createElement('div');
      meta.className = 'hc-meta';
      meta.textContent = 'Range ' + detail.range + ' · midpoint ' + detail.mid.toLocaleString();
      if (detail.interpolated) {
        const badge = document.createElement('span');
        badge.className = 'hc-badge';
        badge.textContent = 'interpolated';
        meta.appendChild(badge);
      }

      const note = document.createElement('div');
      note.className = 'hc-note';
      note.textContent = detail.note || 'No source note for this anchor.';

      card.append(title, meta, note);
    }

    gd.on('plotly_click', function (event) {
      const point = event.points && event.points[0];
      if (!point) return;
      const detail = details.get(point.data.name + '|' + point.x);
      if (detail) show(detail);
    });
  };
}(window.ChartApp));
