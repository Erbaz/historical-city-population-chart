/* Compare column: searchable checkbox list of cities. */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  App.createCompare = function (options) {
    const data = options.data;
    const store = options.store;
    const mainEl = options.mainEl;
    const searchEl = options.searchEl;
    const countryEl = options.countryEl;
    const listEl = options.listEl;
    const noMatchesEl = options.noMatchesEl;
    const countEl = options.countEl;

    const rows = [];

    data.cities.forEach(function (c) {
      const row = document.createElement('div');
      row.className = 'city-row';

      const checkbox = document.createElement('input');
      checkbox.type = 'checkbox';
      checkbox.checked = true;
      checkbox.addEventListener('change', function () {
        store.setSelected(c.city, checkbox.checked);
      });

      const label = document.createElement('button');
      label.className = 'city-name';
      label.type = 'button';
      label.textContent = c.city + ' · ' + c.country;
      label.title = 'Open dossier for ' + c.city;
      label.addEventListener('click', function () {
        store.setCurrentCity(c.city);
      });

      row.append(checkbox, label);
      listEl.appendChild(row);
      rows.push({ row: row, checkbox: checkbox, name: c.city, country: c.country });
    });

    const countries = Array.from(new Set(data.cities.map(c => c.country)))
      .sort((a, b) => a.localeCompare(b));
    countries.forEach(function (country) {
      const option = document.createElement('option');
      option.value = country;
      option.textContent = country;
      countryEl.appendChild(option);
    });

    function filterList() {
      const query = searchEl.value.trim().toLowerCase();
      const country = countryEl.value;
      let shown = 0;

      rows.forEach(function (item) {
        const matches = (!query
            || item.name.toLowerCase().includes(query)
            || item.country.toLowerCase().includes(query))
          && (!country || item.country === country);
        item.row.hidden = !matches;
        if (matches) shown += 1;
      });

      noMatchesEl.hidden = shown > 0;
    }

    searchEl.addEventListener('input', filterList);
    searchEl.addEventListener('search', filterList);
    countryEl.addEventListener('change', filterList);
    filterList();

    options.closeBtn.addEventListener('click', function () {
      mainEl.classList.remove('compare');
    });
    options.checkAllBtn.addEventListener('click', function () {
      store.selectAll();
    });
    options.clearBtn.addEventListener('click', function () {
      store.clear();
    });

    store.subscribe(function (state) {
      rows.forEach(function (item) {
        item.checkbox.checked = state.selected.has(item.name);
        item.row.classList.toggle('active', item.name === state.currentCity);
      });
      countEl.textContent = state.count + ' / ' + state.names.length;
    });

    return { filter: filterList };
  };
}(window.ChartApp));
