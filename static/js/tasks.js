// tasks.js
let tasks = [];

// Add task (shared)
function addTask(title, date, priority) {
    tasks.push({ title, date, priority, completed: false });
    renderTasks?.(); // If renderTasks exists, re-render tasks page
    renderCalendarEvents?.(); // If calendar is loaded, re-render calendar
}

// Toggle complete
function toggleTask(index) {
    tasks[index].completed = !tasks[index].completed;
    renderTasks?.();
    renderCalendarEvents?.();
}

// Edit task
function editTask(index, title, date, priority) {
    tasks[index] = { ...tasks[index], title, date, priority };
    renderTasks?.();
    renderCalendarEvents?.();
}

// Delete task
function deleteTask(index) {
    tasks.splice(index, 1);
    renderTasks?.();
    renderCalendarEvents?.();
}

// Reminders
function showReminders() {
    const today = new Date().toISOString().split('T')[0];
    tasks.forEach(task => {
        if(task.date === today && !task.completed) {
            alert(`Reminder: "${task.title}" is due today!`);
        }
    });
}
