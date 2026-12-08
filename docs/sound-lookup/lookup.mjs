import { parseLabels } from '../inventory.mjs';
import { sounds, bySpelling } from './sounds.mjs';

const byIpa = new Map(sounds.map((sound) => [sound.ipa, sound]));
const spellingMap = new Map(Object.entries(bySpelling));
const categories = new Map([['vowels', 'Vowel'], ['semi-vowels', 'Semivowel'], ['consonants', 'Consonant']]);

export function findSounds(mode, query) {
  if (mode === 'spelling') {
    const key = query.trim().toLowerCase().normalize('NFC');
    return (spellingMap.get(key) ?? []).map((label) => byIpa.get(label));
  }

  const labels = parseLabels(query);
  if (labels.length !== 1 || !byIpa.has('/' + labels[0] + '/')) return [];
  return [byIpa.get('/' + labels[0] + '/')];
}

function renderSound(sound) {
  const item = document.createElement('li');
  item.className = 'sound-result';

  const symbol = document.createElement('div');
  const label = document.createElement('span');
  label.className = 'symbol';
  label.textContent = sound.ipa;
  const category = document.createElement('span');
  category.className = 'sound-category';
  category.textContent = categories.get(sound.category);
  symbol.append(label, category);

  const details = document.createElement('div');
  for (const [labelText, values] of [['Spellings', sound.spellings], ['Examples', sound.examples]]) {
    const line = document.createElement('p');
    const caption = document.createElement('strong');
    caption.textContent = labelText + ' ';
    const text = document.createElement('span');
    text.lang = 'fr';
    text.textContent = values.join(', ');
    line.append(caption, text);
    details.append(line);
  }
  item.append(symbol, details);
  return item;
}

if (typeof document !== 'undefined') {
  const form = document.querySelector('#sound-lookup');
  const query = document.querySelector('#query');
  const status = document.querySelector('#status');
  const results = document.querySelector('#sound-results');

  function showMatches() {
    const mode = form.elements.mode.value;
    const term = query.value.trim();
    const matches = findSounds(mode, term);
    results.replaceChildren(...matches.map(renderSound));
    if (!term) {
      status.textContent = 'Enter one spelling or IPA symbol.';
    } else if (matches.length === 0) {
      status.textContent = 'No exact match in this chart. Check the spelling or try an example.';
    } else {
      const rows = matches.length === 1 ? 'row' : 'rows';
      status.textContent = matches.length + ' chart ' + rows + ' for “' + term + '”.';
    }
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    showMatches();
  });
  for (const button of form.querySelectorAll('[data-query]')) {
    button.addEventListener('click', () => {
      form.elements.mode.value = button.dataset.mode;
      query.value = button.dataset.query;
      showMatches();
    });
  }
  showMatches();
}
