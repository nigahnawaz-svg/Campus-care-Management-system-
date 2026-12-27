from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from collections import deque
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB = "helpdesk.db"

# ---------- Database ----------
def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL
            )
        """)

# ---------- DSA: Binary Search Tree ----------
class TreeNode:
    def __init__(self, ticket):
        self.ticket = ticket
        self.left = None
        self.right = None

class TicketBST:
    """BST stores tickets by numeric ticket ID."""
    def __init__(self):
        self.root = None

    def insert(self, ticket):
        node = TreeNode(ticket)
        if self.root is None:
            self.root = node
            return
        current = self.root
        while True:
            if ticket["id"] < current.ticket["id"]:
                if current.left is None:
                    current.left = node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    return
                current = current.right

    def search(self, ticket_id):
        current = self.root
        while current:
            if ticket_id == current.ticket["id"]:
                return current.ticket
            current = current.left if ticket_id < current.ticket["id"] else current.right
        return None

def get_all_tickets():
    with connect() as con:
        rows = con.execute("SELECT * FROM tickets ORDER BY id").fetchall()
    return [dict(row) for row in rows]

def build_bst(tickets):
    tree = TicketBST()
    for ticket in tickets:
        tree.insert(ticket)
    return tree

# ---------- DSA: Queue (FIFO) ----------
def pending_queue(tickets):
    q = deque()
    for ticket in tickets:
        if ticket["status"] == "Pending":
            q.append(ticket)
    return q

# ---------- DSA: Sorting ----------
def selection_sort(tickets, key):
    """Selection sort: ascending order by the selected field."""
    arr = tickets[:]
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if str(arr[j][key]).lower() < str(arr[min_index][key]).lower():
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

# ---------- DSA: Searching ----------
def linear_search(tickets, keyword):
    keyword = keyword.lower()
    return [
        t for t in tickets
        if keyword in str(t["student"]).lower()
        or keyword in str(t["category"]).lower()
        or keyword in str(t["description"]).lower()
        or keyword == str(t["id"])
    ]

# Stack stores the most recently completed ticket IDs (LIFO).
# It is recreated from completed tickets at startup; newest completion is on top.
def completed_stack(tickets):
    stack = []
    for t in tickets:
        if t["status"] == "Resolved":
            stack.append(t["id"])
    return stack

@app.route("/")
def home():
    tickets = get_all_tickets()
    q = pending_queue(tickets)
    stack = completed_stack(tickets)
    sort_by = request.args.get("sort", "id")
    allowed = {"id", "student", "category", "priority", "status"}
    if sort_by not in allowed:
        sort_by = "id"
    shown = selection_sort(tickets, sort_by)
    keyword = request.args.get("q", "").strip()
    if keyword:
        shown = linear_search(shown, keyword)
    return render_template(
        "index.html", tickets=shown, total=len(tickets),
        pending=len(q), resolved=sum(t["status"] == "Resolved" for t in tickets),
        queue=list(q), stack=stack, sort_by=sort_by, keyword=keyword
    )

@app.route("/add", methods=["POST"])
def add_ticket():
    student = request.form.get("student", "").strip()
    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Normal")
    if not student or not category or not description:
        flash("Please complete all fields.", "error")
        return redirect(url_for("home"))
    if priority not in {"Low", "Normal", "High"}:
        priority = "Normal"
    with connect() as con:
        con.execute(
            "INSERT INTO tickets (student, category, description, priority, status, created_at) VALUES (?, ?, ?, ?, 'Pending', ?)",
            (student, category, description, priority, datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
    flash("Ticket submitted successfully.", "success")
    return redirect(url_for("home"))

@app.route("/resolve/<int:ticket_id>", methods=["POST"])
def resolve_ticket(ticket_id):
    with connect() as con:
        con.execute("UPDATE tickets SET status='Resolved' WHERE id=? AND status='Pending'", (ticket_id,))
    flash(f"Ticket #{ticket_id} marked as resolved.", "success")
    return redirect(url_for("home"))

@app.route("/ticket/<int:ticket_id>")
def find_ticket(ticket_id):
    # BST search by ticket ID
    tree = build_bst(get_all_tickets())
    ticket = tree.search(ticket_id)
    if ticket is None:
        flash("Ticket not found.", "error")
    else:
        flash(f"Found ticket #{ticket_id}: {ticket['student']} — {ticket['status']}.", "success")
    return redirect(url_for("home"))

@app.route("/delete/<int:ticket_id>", methods=["POST"])
def delete_ticket(ticket_id):
    with connect() as con:
        con.execute("DELETE FROM tickets WHERE id=?", (ticket_id,))
    flash(f"Ticket #{ticket_id} deleted.", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
