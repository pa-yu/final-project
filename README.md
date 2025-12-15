# JobTrack

A simple Django web app to track job applications (company, title, status, date applied) with a Chart.js dashboard.

## Where to find requirements
- Form submission view: `/applications/new/`
- Dashboard (Chart.js): `/dashboard/`
- Admin interface: `/admin/`
- XLSX export: `/export/applications.xlsx`
- List + filtering: `/applications/`

## Local setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# final-project
