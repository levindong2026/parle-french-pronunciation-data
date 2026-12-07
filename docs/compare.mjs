import { chart } from './chart.mjs';
import { compareLabels, parseLabels } from './inventory.mjs';

const form = document.querySelector('#compare-form');
const symbols = document.querySelector('#symbols');
const status = document.querySelector('#status');
const resultContent = document.querySelector('#result-content');
const example = symbols.value;

function chip(label) {
  const item = document.createElement('li');
  item.className = 'symbol';
  item.textContent = `/${label}/`;
  return item;
}

function sharedRow({ label, examples }) {
  const item = document.createElement('li');
  const symbol = document.createElement('span');
  const words = document.createElement('span');
  symbol.className = 'symbol';
  symbol.textContent = `/${label}/`;
  words.lang = 'fr';
  words.textContent = examples;
  item.append(symbol, words);
  return item;
}

function renderComparison() {
  const labels = parseLabels(symbols.value);
  resultContent.hidden = labels.length === 0;
  if (!labels.length) {
    status.textContent = 'Enter at least one IPA label to compare.';
    return;
  }

  const { matches, unlisted, other } = compareLabels(labels, chart);
  status.textContent = `${matches.length} of ${labels.length} entered labels have separate chart rows.`;
  document.querySelector('#matches').replaceChildren(...matches.map(sharedRow));
  document.querySelector('#unlisted').replaceChildren(...unlisted.map(chip));
  document.querySelector('#chart-only').replaceChildren(...other.map((row) => chip(row.label)));
  document.querySelector('#no-matches').hidden = matches.length > 0;
  document.querySelector('#no-unlisted').hidden = unlisted.length > 0;
  const otherDetails = document.querySelector('#chart-only-summary').parentElement;
  otherDetails.hidden = other.length === 0;
  document.querySelector('#chart-only-summary').textContent = `Other chart rows (${other.length})`;
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  renderComparison();
});
document.querySelector('#example').addEventListener('click', () => {
  symbols.value = example;
  renderComparison();
  symbols.focus();
});
const citation = document.querySelector('#citation-html');
const citationActions = document.querySelector('#citation-actions');
const citationStatus = document.querySelector('#citation-status');
citationActions.hidden = false;
document.querySelector('#select-citation').addEventListener('click', () => {
  citation.focus();
  citation.select();
  citationStatus.textContent = 'Attribution selected. Use your keyboard or device’s Copy command.';
});
renderComparison();
