import csv, os, secrets
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, send_file, flash, session

app = Flask(__name__)
app.secret_key = os.environ.get("EMPLOYEE_APP_SECRET") or secrets.token_hex(32)
# Set before starting, e.g. in Termux:
#   EMPLOYEE_APP_PASSWORD='your-password' python3 app.py
# If unset, the gate refuses everyone (fail closed, never open by accident).
PASSWORD = os.environ.get("EMPLOYEE_APP_PASSWORD", "")
BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "employee.csv")
FIELDS = ["emp_id", "name", "age", "salary"]

LOGIN_PAGE = """<!doctype html><title>Employee login</title>
<h2>Employee app — login</h2>
{msg}
<form method="post">
  <label>Password <input type="password" name="password" autofocus></label>
  <button type="submit">Enter</button>
</form>"""

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        given = request.form.get("password", "")
        if PASSWORD and secrets.compare_digest(given, PASSWORD):
            session["logged_in"] = True
            return redirect(url_for("index"))
        return LOGIN_PAGE.format(msg="<p>Wrong password.</p>"), 401
    return LOGIN_PAGE.format(msg="")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

def read_rows():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_rows(rows):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

@app.route("/")
@login_required
def index():
    return render_template("index.html", employees=read_rows())

@app.route("/add", methods=["POST"])
@login_required
def add_employee():
    rows = read_rows()
    emp_id = request.form.get("emp_id", "").strip()
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    salary = request.form.get("salary", "").strip()
    if not emp_id or not name:
        flash("ID and name are required.")
    elif any(r.get("emp_id") == emp_id for r in rows):
        flash("Duplicate ID refused.")
    else:
        rows.append({"emp_id": emp_id, "name": name, "age": age, "salary": salary})
        write_rows(rows)
        flash("Employee added successfully")
    return redirect(url_for("index"))

@app.route("/delete/<emp_id>", methods=["POST"])
@login_required
def delete_employee(emp_id):
    rows=read_rows(); kept=[r for r in rows if r.get("emp_id")!=emp_id]
    if len(kept)<len(rows): write_rows(kept); flash("Employee deleted.")
    else: flash("Employee not found.")
    return redirect(url_for("index"))

@app.route("/download")
@login_required
def download():
    return send_file(os.path.abspath(CSV_FILE), as_attachment=True, download_name="employee.csv")

if __name__ == "__main__":
    if not PASSWORD:
        print("WARNING: EMPLOYEE_APP_PASSWORD not set - login gate will refuse everyone.")
    app.run(host="0.0.0.0", port=5000)
