# UniHub

UniHub is a Django academic platform for students, professors, representatives, and administrators. It brings subjects, learning resources, tasks, faculty news, profiles, and campus communication into one connected workspace.

## Table of Contents

- [Overview](#overview)
- [Roles](#roles)
- [Page Guide](#page-guide)
- [Navigation Schema](#navigation-schema)
- [System Architecture](#system-architecture)
- [Database Model](#database-model)
- [Development](#development)
- [Resource Year Format](#resource-year-format)
- [Professor Account Flow](#professor-account-flow)
- [CSS and Template Organization](#css-and-template-organization)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)

## Overview

UniHub provides a separate experience for each account role:

- Students organize their faculty, specialty, academic year, semester, subjects, tasks, and resources.
- Professors choose only a faculty and can browse faculty subjects and publish or view faculty news.
- Representatives can manage shared tasks and verify resources, depending on account permissions.
- Administrators can monitor accounts, subjects, resources, activities, and platform totals.

The project uses Django server-rendered templates, SQLite for local development, Django forms, and static HTML/CSS/JavaScript assets.

## Roles

| Role | Registration | Main access |
|---|---|---|
| Guest | Public login/register pages | Home, about, and public subject browsing |
| Student | Selected during registration | Dashboard, profile, subjects, resources, tasks, news, search |
| Professor | Selected during registration | Faculty subjects and faculty news; restricted setup and profile |
| Representative | Created or assigned by an administrator | Resource verification and shared-task management |
| Administrator | Django superuser or staff account | Admin dashboard and Django admin panel |

## Page Guide

| Route | Page | Description |
|---|---|---|
| `/` | Home | Public landing page with platform overview and product preview |
| `/register/` | Registration | Creates a student or professor account from an account-type dropdown |
| `/login/` | Login | Authenticates by username or email and password; redirects by account role |
| `/logout/` | Logout | Signs out the current account |
| `/student-form/` | Account setup | Students choose faculty, specialty, year, and avatar; professors choose faculty and avatar only |
| `/student-hub/` | Student dashboard | Personalized current subjects, tasks, and recent resources |
| `/subjects/` | Faculty subjects | Professor subject browser for the professor's selected faculty |
| `/my-specialty/` | Specialty subjects | Student view grouped by academic year and semester |
| `/subject/<id>/` | Subject vault | Subject details, resources, and tasks |
| `/subject/<id>/resources/add/` | Add resource | Resource submission form for permitted student or representative accounts |
| `/resources/<id>/verify/` | Verify resource | Resource verification action for permitted accounts |
| `/subject/<id>/tasks/add/` | Add task | Shared task creation for permitted staff or representative accounts |
| `/tasks/<id>/toggle/` | Toggle task | Completes or reopens an allowed task |
| `/search/` | Search | Searches subjects and verified resources |
| `/news/` | News feed | Faculty announcements, posts, comments, likes, and filtering |
| `/profile/` | Profile | Personal details, academic/professor details, avatar, and activity |
| `/about/` | About | Product purpose and founder information |
| `/contact/` | Contact | Logged-in contact form for feedback and reports |
| `/admin-dashboard/` | Admin dashboard | Staff metrics, charts, resources, activity, and messages |
| `/admin/` | Django admin | Full administrative data management |

## Navigation Schema

```mermaid
flowchart TD
    GUEST[Guest] --> HOME[/Home]
    GUEST --> REGISTER[/Register]
    GUEST --> LOGIN[/Login]
    GUEST --> ABOUT[/About]
    GUEST --> NEWS[/News]

    REGISTER --> ROLE{Account type}
    ROLE -->|Student| STUDENT_SETUP[/Student setup]
    ROLE -->|Professor| PROFESSOR_SETUP[/Professor setup]

    STUDENT_SETUP --> STUDENT_DASH[/Student dashboard]
    PROFESSOR_SETUP --> PROFESSOR_SUBJECTS[/Faculty subjects]

    LOGIN --> ROLE_SESSION{Resolved role}
    ROLE_SESSION -->|Student| STUDENT_DASH
    ROLE_SESSION -->|Professor| PROFESSOR_SUBJECTS
    ROLE_SESSION -->|Representative| STUDENT_DASH
    ROLE_SESSION -->|Staff| ADMIN[/Admin dashboard]

    STUDENT_DASH --> SUBJECTS[/My specialty subjects]
    STUDENT_DASH --> SEARCH[/Search]
    STUDENT_DASH --> TASKS[/Tasks]
    STUDENT_DASH --> PROFILE[/Profile]

    SUBJECTS --> SUBJECT[/Subject vault]
    SEARCH --> SUBJECT
    PROFESSOR_SUBJECTS --> SUBJECT

    SUBJECT --> RESOURCE_ADD[/Add resource]
    SUBJECT --> RESOURCE_VERIFY[/Verify resource]
    SUBJECT --> TASK_ADD[/Add task]

    STUDENT_DASH --> NEWS
    PROFESSOR_SUBJECTS --> NEWS
    NEWS --> CONTACT[/Contact]
    PROFILE --> CONTACT

    ADMIN --> DJANGO_ADMIN[/Django admin]
    ADMIN --> NEWS
```

## System Architecture

```mermaid
flowchart LR
    Browser[Browser] --> URLs[Django URL routing]
    URLs --> Views[Views and permissions]
    Views --> Forms[Django forms]
    Views --> Models[Django models]
    Models --> SQLite[(SQLite database)]
    Views --> Templates[Django templates]
    Templates --> CSS[CSS and static assets]
    Templates --> JS[Vanilla JavaScript]
    Templates --> Browser
```

The application follows Django's MVT structure:

1. The browser requests a route in `config/urls.py`.
2. A view in `core/views.py` loads or updates data.
3. Forms validate POST data and file uploads.
4. Models in `core/models.py` read and write SQLite records.
5. Templates render the response with base layout and page-specific CSS/JavaScript.

## Database Model

```mermaid
erDiagram
    FACULTY ||--o{ SPECIALTY : contains
    SPECIALTY ||--o{ SUBJECT : contains
    SUBJECT ||--o{ RESOURCE : has
    SUBJECT ||--o{ TODO : has
    USER ||--|| USER_PROFILE : has
    USER_PROFILE }o--|| FACULTY : professor_faculty
    USER_PROFILE }o--o| SPECIALTY : student_specialty
    USER ||--o{ RESOURCE : submits
    USER ||--o{ TODO : creates
    USER ||--o{ NEWS_POST : authors
    FACULTY ||--o{ NEWS_POST : receives
    NEWS_POST ||--o{ NEWS_COMMENT : has
    NEWS_POST ||--o{ NEWS_LIKE : receives

    FACULTY {
        int id
        string name
        text description
    }
    SPECIALTY {
        int id
        int faculty_id
        string name
        string cycle
    }
    SUBJECT {
        int id
        int specialty_id
        string name
        string code
        int year
        int semester
    }
    USER_PROFILE {
        int id
        int user_id
        string role
        int faculty_id
        int specialty_id
        int current_year
        string semester
        image avatar
    }
    RESOURCE {
        int id
        int subject_id
        string title
        date document_date
        string category
        string url
        bool is_verified
    }
    TODO {
        int id
        int subject_id
        int created_by_id
        int assigned_to_id
        string title
        bool is_completed
    }
    NEWS_POST {
        int id
        int faculty_id
        int author_id
        text content
        image image
        string link_url
    }
```

## Development

### Initial development

The project started with Django models for faculties, specialties, subjects, profiles, resources, tasks, news, comments, likes, contacts, and activity logs. Views and templates were organized around public pages, student onboarding, subject browsing, account profiles, and staff administration.

The first implementation established:

- A reusable base template and shared navbar.
- Responsive dashboard and public landing pages.
- Faculty and specialty-based student navigation.
- Subject detail pages with resources and tasks.
- News posts, comments, and likes.
- Profile management and avatar uploads.
- Admin dashboard totals and charts.
- Contact-message handling.
- Django tests for permissions and core workflows.

### Resource date update

Resources previously used only their title when displayed. The resource model was expanded with a `document_date` field and a normalized display name.

The display format is:

```text
Name - YYYY
```

The year is derived from `Resource.document_date`, not `Resource.created_at`. This means an old resource can keep the year shown on the document itself.

The resource date was added to:

- The Django resource model.
- The resource creation form.
- The subject vault.
- Search results.
- The student dashboard.
- The admin dashboard.
- Migration `0015_resource_document_date.py`.

### Professor account update

Public registration now includes a dropdown account type:

- Student
- Professor

Professor profiles use a separate `ProfessorProfileForm`. They collect:

- Faculty
- Profile picture

They do not collect:

- Specialty
- Academic year
- Semester information

Professor login redirects to the faculty subject list. Professors can use news and subject pages for their selected faculty. They are restricted from:

- Search
- The student dashboard
- Resource submission
- Resource verification
- Task creation

The data model gained `UserProfile.faculty`, and migration `0016_userprofile_faculty.py` records the schema change.

### Role restrictions

Server-side checks were added to views as well as template conditions. UI controls are hidden where possible, but restricted actions are also rejected by Django views, preventing direct URL access or forged requests.

### Navigation update

The shared navbar now changes for professors:

- Professors see News and Subjects.
- Professors do not see the student search or My Hub controls.
- Students continue to see the normal public and student navigation.

The dashboard maintains consistent shared navbar dimensions instead of using a dashboard-only compact navbar.

### HTML and CSS cleanup

Page-specific CSS embedded in `<style>` blocks was moved into external stylesheet files.

No font-size inline controls remain in HTML templates. Font size and typography should be owned by CSS, while templates contain structure and dynamic content.

The original font sizing was restored after testing showed excessive visual scaling. Dashboard, subject, resource, task, and list styles remain controlled by their existing CSS files.

## Resource Year Format

Example model and template behavior:

```python
@property
def display_name(self):
    return f"{self.title} - {self.document_date.year}"
```

Template usage:

```django
<strong>{{ resource.display_name }}</strong>
```

Example output:

```text
Hydrology exam - 2024
```

## Professor Account Flow

```mermaid
sequenceDiagram
    actor User
    participant Register
    participant Profile
    participant ProfessorForm
    participant Dashboard

    User->>Register: Select Professor account type
    Register->>Profile: Create UserProfile with professor role
    Register->>ProfessorForm: Redirect to professor setup
    User->>ProfessorForm: Upload avatar and choose faculty
    ProfessorForm->>Profile: Save avatar and faculty
    ProfessorForm->>Dashboard: Redirect to faculty subject list
```

## CSS and Template Organization

| File | Responsibility |
|---|---|
| `static/css/style.css` | Global layout, navbar, buttons, forms, shared page components |
| `static/css/student-hub.css` | Student dashboard and dashboard-specific components |
| `static/css/auth.css` | Login and registration |
| `static/css/news.css` | News feed and post UI |
| `static/css/profile.css` | Profile page |
| `static/css/contact.css` | Contact form |
| `static/css/campus.css` | Subject and campus pages |
| `static/css/search.css` | Search page |
| `static/css/admin-dashboard.css` | Admin analytics and tables |
| `static/css/specialty-subjects.css` | Specialty subject organization |
| `templates/base.html` | Shared document structure and navbar |

## Tech Stack

- Python
- Django
- SQLite
- Pillow
- Django templates
- HTML5
- CSS
- Vanilla JavaScript
- Lucide icons
- Montserrat fonts

No Node.js or frontend build system is required.

## Project Structure

```text
UniHub_Django_Project/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── static/
│   ├── css/
│   ├── js/
│   └── img/
├── templates/
│   ├── academics/
│   ├── news/
│   ├── profiles/
│   └── registration/
├── media/
├── db.sqlite3
├── manage.py
├── requirements.txt
├── Project_updates.md
└── README.md
```

## Installation

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If script execution is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Database Setup

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Create faculties, specialties, subjects, and professor/representative assignments through Django admin.

## Testing

Run Django checks:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
```

Run tests:

```powershell
python manage.py test
```

The test suite covers registration, profiles, public browsing, permissions, semester and year logic, news, resources, tasks, search, and account restrictions.

## Deployment

Before deployment:

1. Set a strong secret key.
2. Disable Django debug mode.
3. Add production hosts and allowed origins.
4. Configure persistent uploaded media storage.
5. Use PostgreSQL or another production database if needed.
6. Configure static file collection:

```powershell
python manage.py collectstatic
```

Example environment values:

```text
DJANGO_SECRET_KEY=replace-with-a-secret
DJANGO_DEBUG=0
DJANGO_ALLOWED_HOSTS=your-domain.com,localhost,127.0.0.1
```

For PythonAnywhere or another WSGI host, map the WSGI application to `config.wsgi.application` and configure static and media paths through the hosting panel.

## Troubleshooting

### Migration issues

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Missing static assets

Confirm files exist below `static/` and run `collectstatic` for deployment.

### Professor cannot open subjects

Confirm the account profile has:

- `role = professor`
- A faculty selected in the setup form

### Professor cannot log in to dashboard

Professor login intentionally redirects to `/subjects/`. The student `/student-hub/` route redirects professor accounts back to the faculty subject list.

### Search unavailable to professor

Search is intentionally restricted for professor accounts. Professors use `/subjects/` and `/news/`.
