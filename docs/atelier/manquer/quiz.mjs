const quiz = document.querySelector("#quiz");
const result = document.querySelector("#result");
const solutions = document.querySelector("#solutions");
const answers = {
  train: "missed",
  platform: "missing",
  fare: "short",
};

document.querySelector("#actions").hidden = false;
quiz.addEventListener("submit", (event) => {
  event.preventDefault();
  const selections = new FormData(quiz);
  const questions = Object.entries(answers);
  const correct = questions.filter(([question, answer]) => selections.get(question) === answer);
  result.textContent = `Score : ${correct.length}/${questions.length}. Le corrigé est ouvert ci-dessous.`;
  solutions.open = true;
});

function clearFeedback() {
  result.textContent = "";
  solutions.open = false;
}

quiz.addEventListener("change", clearFeedback);
quiz.addEventListener("reset", clearFeedback);
