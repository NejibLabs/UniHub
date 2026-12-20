# UniHub Updates

Updated on December 20, 2026.

## Resource Names and Dates

**Before**

- Resources were displayed using only their title.
- Resource document dates existed, but the name did not include the year.

**Now**

- Resource names use the format: `Name - YYYY`.
- The year comes from `Resource.document_date`.
- Resource titles are displayed consistently in:
  - Subject vault pages
  - Search results
  - Student dashboard
  - Admin dashboard
- `Resource.display_name` and `Resource.__str__()` now return the formatted name.

## Professor Accounts

**Before**

- Registration created only student accounts.
- Every setup page offered faculty, specialty, and academic year fields.
- Professors had the same resource and dashboard permissions as other account roles.

**Now**

- Registration offers a **Student** or **Professor** account type dropdown.
- Professor accounts have a dedicated setup form containing only:
  - Faculty
  - Profile picture
- Professor accounts do not receive specialty or academic year fields.
- Professors can access only:
  - News
  - Subjects belonging to their faculty
  - Their profile
- Professors are restricted from:
  - Student dashboard content
  - Search
  - Adding or verifying resources
  - Creating tasks
- Added `UserProfile.faculty` and migration `0016_userprofile_faculty.py`.
- Added a `/subjects/` faculty subject-list view.

## Navbar

**Before**

- The dashboard navbar used smaller dashboard-specific spacing and dimensions.

**Now**

- Dashboard and other pages use the shared navbar dimensions:
  - 62px minimum height
  - 24px horizontal padding
  - 25px gap
  - Shared 1320px maximum container width

## Font and HTML CSS Cleanup

**Before**

- Font sizes were changed in several places while refining the dashboard.
- Some About and setup styles were embedded in HTML `<style>` blocks.

**Now**

- Original font sizes are restored.
- No font-size inline controls remain in HTML templates.
- No template `<style>` blocks remain.
- About and student setup CSS rules are handled by `static/css/style.css`.
- Only CSS should control font size and styling.

## Main Files Changed

- `core/models.py`
- `core/forms.py`
- `core/views.py`
- `core/admin.py`
- `core/migrations/0016_userprofile_faculty.py`
- `config/urls.py`
- `templates/registration/register.html`
- `templates/registration/student_form.html`
- `templates/academics/subject_list.html`
- `templates/academics/subject_vault.html`
- `templates/academics/student_hub.html`
- `templates/base.html`
- `templates/about.html`
- `static/css/style.css`
- `static/css/student-hub.css`
- `core/tests.py`
