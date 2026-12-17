'use strict';
// Read the controls, change only the live output and leave the source tables intact.
const el = id => document.getElementById(id);
if (el('model')) {
  const update = () => {
    const lift = Number(el('lift').value), margin = Number(el('margin').value);
    const {weeks, cost} = el('model').dataset;
    const value = lift * margin * weeks - cost;
    el('lv').textContent = lift;
    el('mv').textContent = '₹' + margin;
    el('net').textContent = (value < 0 ? '−' : value ? '+' : '') + '₹' + Math.abs(value).toLocaleString('en-IN');
    el('break').textContent = 'Break-even at ' + (cost / margin / weeks).toFixed(2) + ' packs per store per week';
  };
  el('model').addEventListener('input', update);
  el('model').addEventListener('reset', () => requestAnimationFrame(update));
  update();
}
if (el('threshold')) {
  const change = () => {
    document.querySelectorAll('.monthly').forEach((chart, i) => {
      chart.hidden = i !== el('threshold').selectedIndex;
      if (!chart.hidden) el('peak').textContent = chart.querySelector('svg').getAttribute('aria-label');
    });
  };
  el('threshold').addEventListener('change', change);
  change();
}
if (el('done')) {
  const change = () => {
    el('state').textContent = (el('done').checked ? '4 of 4 calls complete (100%).' : '3 of 4 calls complete (75%).') + ' Attendance stays at 78.1%.';
  };
  el('done').addEventListener('change', change);
  change();
}
// How it works: browser input events update a calculation, switch an existing
// chart, or simulate one call. Nothing is saved or sent to a server.
