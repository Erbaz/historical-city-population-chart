/* Entry point: build the store, mount each component and wire them together. */
(function (App) {
  'use strict';

  const data = window.CHART_DATA;
  const dossiers = window.CITY_DOSSIERS || {};
  const store = App.createStore(data);
  const byId = id => document.getElementById(id);
  const mainEl = byId('main');

  document.getElementById('subtitle').textContent =
    data.meta.span + ' · midpoint of each published range. Click a legend city to ' +
    'isolate it and read its dossier on the right; click a point to pin its note below.';

  const chart = App.createChart({
    data: data,
    store: store,
    gd: byId('chart'),
    wrap: byId('chartWrap'),
    onPick: function (name) {
      store.isolate(name);
      store.setCurrentCity(name);
    }
  });

  App.createCard({
    data: data,
    gd: byId('chart'),
    card: byId('hovercard')
  });

  App.createCompare({
    data: data,
    store: store,
    mainEl: mainEl,
    searchEl: byId('citySearch'),
    countryEl: byId('country'),
    listEl: byId('cityList'),
    noMatchesEl: byId('noMatches'),
    countEl: byId('cmpCount'),
    checkAllBtn: byId('cmpAll'),
    clearBtn: byId('cmpNone'),
    closeBtn: byId('closeCompare')
  });

  App.createDossier({
    dossiers: dossiers,
    store: store,
    titleEl: byId('dossierTitle'),
    bodyEl: byId('dossierBody'),
    toggleBtn: byId('panelToggleLine'),
    closeBtn: byId('closeDossier'),
    compareBtn: byId('panelCompare'),
    onOpenCompare: function () {
      mainEl.classList.add('compare');
    }
  });

  App.createToolbar({
    store: store,
    chart: chart,
    mainEl: mainEl,
    countEl: byId('count'),
    selCountEl: byId('selCount'),
    compareToggle: byId('compareToggle'),
    showAllBtn: byId('showAll'),
    hideAllBtn: byId('hideAll'),
    showRangesBtn: byId('showRanges'),
    hideRangesBtn: byId('hideRanges'),
    logBtn: byId('logY')
  });
}(window.ChartApp));
