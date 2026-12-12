/* Shared state: which cities are visible and which dossier is open.
 *
 * Everything lives on window.ChartApp so the files can be loaded as ordinary
 * classic scripts (no bundler, works from file:// and GitHub Pages).
 */
window.ChartApp = window.ChartApp || {};
(function (App) {
  'use strict';

  App.createStore = function (data) {
    const names = data.cities.map(c => c.city);
    const selected = new Set(names);
    const listeners = new Set();
    let currentCity = null;

    function snapshot() {
      return { names: names, selected: selected, currentCity: currentCity, count: selected.size };
    }

    function emit() {
      const state = snapshot();
      listeners.forEach(listener => listener(state));
    }

    return {
      data: data,
      names: names,
      snapshot: snapshot,

      isSelected: name => selected.has(name),

      setSelected: function (name, on) {
        if (on) selected.add(name);
        else selected.delete(name);
        emit();
      },

      toggle: function (name) {
        if (selected.has(name)) selected.delete(name);
        else selected.add(name);
        emit();
      },

      isolate: function (name) {
        selected.clear();
        selected.add(name);
        emit();
      },

      selectAll: function () {
        names.forEach(name => selected.add(name));
        emit();
      },

      clear: function () {
        selected.clear();
        emit();
      },

      setCurrentCity: function (name) {
        if (currentCity === name) return;
        currentCity = name;
        emit();
      },

      subscribe: function (listener) {
        listeners.add(listener);
        listener(snapshot());
        return function unsubscribe() { listeners.delete(listener); };
      }
    };
  };
}(window.ChartApp));
