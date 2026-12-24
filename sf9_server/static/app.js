function showError(message) {
  document.getElementById("error").textContent = message;
}

async function analyze() {
  const text = document.getElementById("text").value;
  const op = document.getElementById("op").value;
  const n = document.getElementById("n").value.trim();

  // Простейшая клиентская проверка (сохраняем эшелонированную защиту)
  if (!text.trim()) {
    showError("Введите текст");
    document.getElementById("result").textContent = "";
    return;
  }
  showError("");

  const params = new URLSearchParams({ text: text, op: op });
  if (n) params.set("n", n);

  try {
    const response = await fetch("/api/analyze?" + params.toString());
    const data = await response.json();
    if (!response.ok) {
      showError("Сервер отклонил запрос: " + data.error);
      document.getElementById("result").textContent = "";
      return;
    }
    document.getElementById("result").textContent =
      "Результат: " + JSON.stringify(data.result, null, 2);
  } catch (e) {
    showError("Ошибка соединения с сервером");
  }
}

document.getElementById("analyze-form").addEventListener("submit", function (event) {
  event.preventDefault();
  analyze();
});