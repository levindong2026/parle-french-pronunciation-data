const form = document.querySelector("#filters");
const resultsBar = document.querySelector("#results-bar");
const status = document.querySelector("#result-count");
const reset = document.querySelector("#reset");
const empty = document.querySelector("#empty");
const resources = [...document.querySelectorAll("#resources > li")];

function updateResults() {
  const { level, format, language } = form.elements;
  const criteria = [
    [level.value, "levels"],
    [format.value, "formats"],
    [language.value, "languages"],
  ];

  let visible = 0;
  for (const resource of resources) {
    const matches = criteria.every(([value, field]) => !value || resource.dataset[field].split(" ").includes(value));
    resource.hidden = !matches;
    visible += Number(matches);
  }

  empty.hidden = visible !== 0;
  reset.hidden = !criteria.some(([value]) => value);
  status.textContent = visible === 1 ? "1 activité" : `${visible} activités`;
}

form.addEventListener("submit", (event) => event.preventDefault());
form.addEventListener("change", updateResults);
reset.addEventListener("click", () => {
  form.reset();
  updateResults();
  form.elements.level.focus();
});

updateResults();
form.hidden = false;
resultsBar.hidden = false;
