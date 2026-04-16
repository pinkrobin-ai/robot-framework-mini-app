const list = document.querySelector("#task-list");
const form = document.querySelector("#task-form");
const input = document.querySelector("#task-title");
const doneCount = document.querySelector("#done-count");
const openCount = document.querySelector("#open-count");

async function request(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  return response.json();
}

function renderTask(task) {
  const item = document.createElement("li");
  item.className = task.done ? "task done" : "task";

  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  checkbox.checked = task.done;
  checkbox.addEventListener("change", async () => {
    await request(`/api/tasks/${task.id}`, {
      method: "PATCH",
      body: JSON.stringify({ done: checkbox.checked }),
    });
    await load();
  });

  const title = document.createElement("span");
  title.textContent = task.title;

  item.append(checkbox, title);
  return item;
}

async function load() {
  const [{ tasks }, summary] = await Promise.all([
    request("/api/tasks"),
    request("/api/summary"),
  ]);

  doneCount.textContent = summary.done;
  openCount.textContent = summary.open;
  list.replaceChildren(...tasks.map(renderTask));
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const title = input.value.trim();
  if (!title) return;

  await request("/api/tasks", {
    method: "POST",
    body: JSON.stringify({ title }),
  });
  input.value = "";
  await load();
});

load();
