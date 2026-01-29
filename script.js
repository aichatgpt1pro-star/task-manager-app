const taskForm = document.getElementById("task-form");
const taskTitle = document.getElementById("task-title");
const taskDesc = document.getElementById("task-desc");
const taskList = document.getElementById("task-list");
const taskTemplate = document.getElementById("task-template");
const activeCount = document.getElementById("active-count");
const totalCount = document.getElementById("total-count");
const filterButtons = document.querySelectorAll(".filter-btn");

const STORAGE_KEY = "taskflow.tasks";
let tasks = [];
let currentFilter = "all";

const loadTasks = () => {
  const saved = localStorage.getItem(STORAGE_KEY);
  tasks = saved ? JSON.parse(saved) : [];
};

const saveTasks = () => {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
};

const updateCounts = () => {
  const activeTasks = tasks.filter((task) => !task.completed).length;
  activeCount.textContent = activeTasks;
  totalCount.textContent = tasks.length;
};

const renderEmptyState = () => {
  taskList.innerHTML = "";
  const emptyState = document.createElement("div");
  emptyState.className = "empty-state";
  emptyState.innerHTML = `
    <i class="fa-regular fa-face-smile"></i>
    <p>You're all caught up. Add a new task to get started.</p>
  `;
  taskList.appendChild(emptyState);
};

const renderTasks = () => {
  taskList.innerHTML = "";
  const filteredTasks = tasks.filter((task) => {
    if (currentFilter === "active") return !task.completed;
    if (currentFilter === "completed") return task.completed;
    return true;
  });

  if (filteredTasks.length === 0) {
    renderEmptyState();
    return;
  }

  filteredTasks.forEach((task) => {
    const taskNode = taskTemplate.content.cloneNode(true);
    const card = taskNode.querySelector(".task-card");
    const checkbox = taskNode.querySelector("input[type='checkbox']");
    const title = taskNode.querySelector("h3");
    const desc = taskNode.querySelector("p");
    const deleteBtn = taskNode.querySelector("[data-action='delete']");

    card.dataset.id = task.id;
    title.textContent = task.title;
    desc.textContent = task.description || "No description provided.";
    checkbox.checked = task.completed;

    if (task.completed) {
      card.classList.add("completed");
    }

    checkbox.addEventListener("change", () => toggleTask(task.id));
    deleteBtn.addEventListener("click", () => deleteTask(task.id));

    taskList.appendChild(taskNode);
  });
};

const addTask = (title, description) => {
  const newTask = {
    id: crypto.randomUUID(),
    title,
    description,
    completed: false,
    createdAt: new Date().toISOString(),
  };
  tasks.unshift(newTask);
  saveTasks();
  updateCounts();
  renderTasks();
};

const toggleTask = (id) => {
  tasks = tasks.map((task) =>
    task.id === id ? { ...task, completed: !task.completed } : task
  );
  saveTasks();
  updateCounts();
  renderTasks();
};

const deleteTask = (id) => {
  tasks = tasks.filter((task) => task.id !== id);
  saveTasks();
  updateCounts();
  renderTasks();
};

const setFilter = (filter) => {
  currentFilter = filter;
  filterButtons.forEach((btn) =>
    btn.classList.toggle("active", btn.dataset.filter === filter)
  );
  renderTasks();
};

taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = taskTitle.value.trim();
  const description = taskDesc.value.trim();
  if (!title) return;
  addTask(title, description);
  taskForm.reset();
});

filterButtons.forEach((button) => {
  button.addEventListener("click", () => setFilter(button.dataset.filter));
});

loadTasks();
updateCounts();
renderTasks();
