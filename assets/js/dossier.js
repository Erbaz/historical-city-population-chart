/* Dossier column: renders the Markdown for the city currently selected in the store. */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  App.createDossier = function (options) {
    const dossiers = options.dossiers;
    const store = options.store;
    const titleEl = options.titleEl;
    const bodyEl = options.bodyEl;
    const toggleBtn = options.toggleBtn;
    let renderedCity;

    function render(name) {
      renderedCity = name;
      if (name === null) {
        titleEl.textContent = 'City dossier';
        bodyEl.innerHTML =
          '<div class="hc-empty">Click a city in the legend to open its dossier here.</div>';
        return;
      }
      titleEl.textContent = name;
      const markdown = dossiers[name];
      bodyEl.innerHTML = markdown
        ? marked.parse(markdown, { breaks: true })
        : '<p>No dossier is available for ' + name + '.</p>';
      bodyEl.scrollTop = 0;
    }

    store.subscribe(function (state) {
      if (state.currentCity !== renderedCity) render(state.currentCity);
      if (state.currentCity) {
        toggleBtn.textContent = state.selected.has(state.currentCity) ? 'Hide line' : 'Show line';
      }
    });

    options.closeBtn.addEventListener('click', function () {
      store.setCurrentCity(null);
    });

    toggleBtn.addEventListener('click', function () {
      const city = store.snapshot().currentCity;
      if (city) store.toggle(city);
    });

    options.compareBtn.addEventListener('click', function () {
      options.onOpenCompare();
    });
  };
}(window.ChartApp));
