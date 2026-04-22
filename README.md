# Student Recruitment Dashboard

A Django-based student recruitment dashboard with SQLite database. Allows adding new student leads and filtering/searching them by course interest and status.

---

## 🤖 AI Tool Used

**Antigravity**

---

## 💬 Prompts Used for Code Generation

The following files were generated using AI (Antigravity):

### `models.py`
> "Create a Django model named Student with fields: name, email, course_interest, status, and created_at. Add choices for course_interest (Python, Web Development, Data Science, Machine Learning, Cyber Security, Cloud Computing, Mobile Development, Other) and status (New, Contacted, Enrolled, Dropped). Set default ordering by latest created."

### `views.py`
> "Create Django views for listing all students with search by name/email and filter by course_interest, and a separate view to add a new student using a ModelForm. Show success message on successful save and redirect to the list view."

### `urls.py`
> "Create URL patterns for the students app with two routes — one for the student list view at root and one for the add student form at /add/."

### `templates/`
> "Create Django HTML templates using Bootstrap 5 with a dark theme. Include a base template with navbar, a student list page with stat cards, search bar, course filter dropdown, and a styled table showing student details with colored status badges, and an add student form page with labelled input fields and a save button."

---

## ✋ Manual Changes

The following changes were made manually after AI code generation:

- **Text color fixes** — Table cell text, student names, emails, and course details were not visible due to Bootstrap 6 CSS variable conflicts. Manually overrode `--bs-table-color` and `--bs-table-bg` CSS variables to force dark text on white table rows.
- **Form layout adjustments** — Adjusted padding, spacing, and field ordering on the Add Student form for better visual flow.
- **Icon additions** — Added Bootstrap Icons (`bi-person`, `bi-envelope`, `bi-book`, `bi-activity`, etc.) to form field labels and navbar manually for a more polished look.
- **Navbar cleanup** — Removed the "BETA" badge pill from the navbar.
- **Label brightness** — Increased form label font-weight and color brightness so labels are clearly readable on the dark background.
- **Placeholder color** — Manually tuned placeholder text color to be visible but subtle (`#94a3b8`).
- **Seed data cleanup** — Deleted all auto-seeded sample student records so the database was clean for real data entry.

---

## ⚡ Challenges Faced

**None.**

This type of Django project (model → form → list view → templates) is very familiar territory. Having done similar projects multiple times before, the structure and code patterns were already well known. The setup, migrations, and wiring of URLs/views/templates went smoothly without any blockers.

---

## 🚀 How to Run

```bash
# 1. Navigate to the project root (where manage.py is)
cd /path/to/student

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install django

# 4. Apply migrations
python3 manage.py migrate

# 5. Create superuser (for admin access)
python3 manage.py createsuperuser

# 6. Start the server
python3 manage.py runserver
```

Then open: [http://127.0.0.1:8000](http://127.0.0.1:8000)
Admin panel: [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

---

## 📁 Project Structure

```
student/
├── manage.py
├── db.sqlite3
├── recruit_dashboard/        # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── students/                 # App
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── admin.py
    └── templates/students/
        ├── base.html
        ├── student_list.html
        └── add_student.html
```
