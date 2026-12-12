/* Top toolbar: bulk visibility, ranges, scale, compare toggle and Escape handling. */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  App.createToolbar = function (options) {
    const store = options.store;
    const chart = options.chart;
    const mainEl = options.mainEl;

    options.compareToggle.addEventListener('click', function () {
      mainEl.classList.toggle('compare');
    });

    options.showAllBtn.addEventListener('click', function () {
      store.selectAll();
    });

    options.hideAllBtn.addEventListener('click', function () {
      store.clear();
    });

    options.showRangesBtn.addEventListener('click', function () {
      chart.setRanges(true);
    });

    options.hideRangesBtn.addEventListener('click', function () {
      chart.setRanges(false);
    });

    options.logBtn.addEventListener('click', function () {
      const log = chart.toggleScale();
      this.textContent = log ? 'Linear scale' : 'Log scale';
    });

    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      mainEl.classList.remove('compare');
      store.setCurrentCity(null);
    });

    store.subscribe(function (state) {
      options.countEl.textContent = state.count + ' of ' + state.names.length + ' cities shown';
      options.selCountEl.textContent = state.count;
    });
  };
}(window.ChartApp));
