# University Helpdesk — DSA Project

## Real-life problem
Students often need to report university issues such as IT problems, library matters, transport, fees or classroom maintenance. This web app lets students submit tickets and lets a helpdesk operator search, sort, resolve and track them.

## Technologies
- Python 3
- Flask (Python web framework)
- SQLite (database)
- HTML and CSS (frontend)

## DSA topics demonstrated
1. **Queue (FIFO):** pending tickets are displayed in the order they were submitted.
2. **Stack (LIFO):** resolved ticket IDs are displayed with the most recently resolved first.
3. **Binary Search Tree:** ticket records are inserted by ID; the “BST find” link searches by ticket ID.
4. **Searching:** linear search checks student name, category, description and ID.
5. **Sorting:** selection sort sorts tickets by ID, student, category, priority or status.

## Run the project
1. Install Python 3.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `python -m venv venv`
   - Windows activate: `venv\\Scripts\\activate`
4. Install packages: `pip install -r requirements.txt`
5. Start: `python app.py`
6. Open the address shown in the terminal, usually `http://127.0.0.1:5000`.

The SQLite database `helpdesk.db` is created automatically when the app starts. Keep `app.py`, `templates/` and `static/` together in the same folder.

## Suggested project presentation
**Project title:** University Helpdesk Management System Using Data Structures

**Problem statement:** University students need a simple and organized way to report service problems and track whether they are pending or resolved.

**Objectives:**
- Submit and store student complaints/requests.
- Process pending requests in FIFO order.
- Search for a ticket quickly by its ID using a BST.
- Search ticket details using linear search.
- Sort tickets using selection sort.
- Show recently resolved tickets using stack (LIFO).

**How to demonstrate in viva:**
1. Submit three tickets with different categories.
2. Show that pending tickets appear in queue order.
3. Click “BST find” for a ticket ID.
4. Search by a student's name or category.
5. Sort by priority or student.
6. Resolve one ticket and show it at the top of the resolved stack.

## Important note for academic explanation
This is a learning project. The queue and stack views are reconstructed from the saved ticket records each time the page loads. The BST is also built from database records before a ticket-ID search. For a larger production system, authentication, role permissions, stronger validation and more efficient database indexing should be added.
