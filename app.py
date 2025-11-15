from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # Needed for sessions

# -----------------------------------
# 🧾 In-memory "databases"
# -----------------------------------
tasks = []
events = []
customers = []
finance_data = {
    "income": [],
    "expenses": []
}

# Simple in-memory user storage
users = {}  # {username: password}

# -----------------------------------
# 🌐 AUTH ROUTES
# -----------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        
        # Check if user already exists
        if email in users:
            flash("Email already registered. Please log in.", "danger")
            return redirect(url_for("register"))
        
        # Save the new user
        users[email] = password
        
        # Flash success message and redirect to login
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("login"))
    
    return render_template("register.html")



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        # Debug print to verify form data
        print("EMAIL:", email)
        print("PASS:", password)
        print("USERS:", users)

        if email in users and users[email] == password:
            session["user"] = email  # <-- NECESSARY
            flash("Login successful!", "success")
            print("SESSION AFTER LOGIN:", session)
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")




@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully", "success")
    return redirect(url_for("login"))

# -----------------------------------
# 🌐 WEB ROUTES
# -----------------------------------
from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            print("BLOCKED — NO USER IN SESSION")
            flash("Please log in first!", "warning")
            return redirect(url_for("login"))
        print("USER IN SESSION:", session["user"])
        return f(*args, **kwargs)
    return decorated_function



@app.route('/')
@login_required
def dashboard():
    return render_template('dashboard.html', user=session.get("user"))


@app.route('/tasks')
@login_required
def tasks_page():
    return render_template('tasks.html', user=session.get("user"))

@app.route('/customers')
@login_required
def customers_page():
    return render_template('customers.html', user=session.get("user"))

@app.route('/finance')
@login_required
def finance_page():
    return render_template('finance.html', user=session.get("user"))

@app.route('/calendar')
@login_required
def calendar_page():
    return render_template('calendar.html', user=session.get("user"))

# -----------------------------------
# 🔗 API ROUTES
# (unchanged from your code)
# -----------------------------------

# -------- TASKS --------
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def add_task():
    new_task = request.json
    new_task["id"] = len(tasks) + 1
    tasks.append(new_task)
    return jsonify({"message": "Task added", "task": new_task}), 201

@app.route('/api/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    data = request.json
    for task in tasks:
        if task["id"] == id:
            task.update(data)
            return jsonify({"message": "Task updated", "task": task})
    return jsonify({"message": "Task not found"}), 404

@app.route('/api/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    global tasks
    tasks = [t for t in tasks if t["id"] != id]
    return jsonify({"message": "Task deleted"})

# -------- EVENTS --------
@app.route('/api/events', methods=['GET'])
def get_events():
    return jsonify(events)

@app.route('/api/events', methods=['POST'])
def add_event():
    new_event = request.json
    new_event["id"] = len(events) + 1
    events.append(new_event)
    return jsonify({"message": "Event added", "event": new_event}), 201

@app.route('/api/events/<int:id>', methods=['PUT'])
def update_event(id):
    data = request.json
    for event in events:
        if event["id"] == id:
            event.update(data)
            return jsonify({"message": "Event updated", "event": event})
    return jsonify({"message": "Event not found"}), 404

@app.route('/api/events/<int:id>', methods=['DELETE'])
def delete_event(id):
    global events
    events = [e for e in events if e["id"] != id]
    return jsonify({"message": "Event deleted"})

# -------- CUSTOMERS --------
@app.route('/api/customers', methods=['GET'])
def get_customers():
    return jsonify(customers)

@app.route('/api/customers', methods=['POST'])
def add_customer():
    new_customer = request.json
    new_customer["id"] = len(customers) + 1
    customers.append(new_customer)
    return jsonify({"message": "Customer added", "customer": new_customer}), 201

@app.route('/api/customers/<int:id>', methods=['PUT'])
def update_customer(id):
    data = request.json
    for customer in customers:
        if customer["id"] == id:
            customer.update(data)
            return jsonify({"message": "Customer updated", "customer": customer})
    return jsonify({"message": "Customer not found"}), 404

@app.route('/api/customers/<int:id>', methods=['DELETE'])
def delete_customer(id):
    global customers
    customers = [c for c in customers if c["id"] != id]
    return jsonify({"message": "Customer deleted"})

# -------- FINANCE --------
@app.route('/api/finance', methods=['GET'])
def get_finance():
    return jsonify(finance_data)

@app.route('/api/finance', methods=['POST'])
def add_finance_item():
    data = request.json
    if data.get("type") == "income":
        finance_data["income"].append({"source": data["source"], "amount": data["amount"]})
    elif data.get("type") == "expense":
        finance_data["expenses"].append({"category": data["category"], "amount": data["amount"]})
    return jsonify({"message": "Finance updated", "data": finance_data}), 201

if __name__ == "__main__":
    app.run(debug=True)
