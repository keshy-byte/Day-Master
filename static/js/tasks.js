// =========================
// Load & Save Tasks
// =========================

let tasks = [];

function saveTasks() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

function loadTasks() {
    const saved = JSON.parse(localStorage.getItem("tasks"));
    if (Array.isArray(saved)) {
        tasks = saved;
    }
}

loadTasks(); // Load tasks immediately on page load


// =========================
// Task Functions
// =========================

// Add task
function addTask(title, date, priority) {
    tasks.push({ title, date, priority, completed: false });
    saveTasks();
    renderTasks?.();
    renderCalendarEvents?.();
}

// Toggle complete
function toggleTask(index) {
    tasks[index].completed = !tasks[index].completed;
    saveTasks();
    renderTasks?.();
    renderCalendarEvents?.();
}

// Edit task
function editTask(index, title, date, priority) {
    tasks[index] = { ...tasks[index], title, date, priority };
    saveTasks();
    renderTasks?.();
    renderCalendarEvents?.();
}

// Delete task
function deleteTask(index) {
    tasks.splice(index, 1);
    saveTasks();
    renderTasks?.();
    renderCalendarEvents?.();
}


// =========================
// Reminders
// =========================

function showReminders() {
    const today = new Date().toISOString().split('T')[0];
    tasks.forEach(task => {
        if (task.date === today && !task.completed) {
            alert(`Reminder: "${task.title}" is due today!`);
        }
    });
}
