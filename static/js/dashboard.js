function displayUpcomingTasks() {
    const tasks = JSON.parse(localStorage.getItem("tasks")) || [];
    const container = document.getElementById("upcomingTasks");

    container.innerHTML = ""; // clear old items

    const today = new Date();

    tasks.forEach(task => {
        const due = new Date(task.date);
        const diffDays = (due - today) / (1000 * 60 * 60 * 24);

        if (diffDays >= 0 && diffDays <= 2 && !task.completed) {
            const item = document.createElement("li");
            item.textContent = `${task.title} — Due: ${task.date}`;
            container.appendChild(item);
        }
    });
}

displayUpcomingTasks();
