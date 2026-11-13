# Ujjal Rajbanshi | Web Development & REST API Portfolio

A responsive Django portfolio with a dark navy/blue interface, PostgreSQL support, Django REST Framework endpoints, projects, services, skills, contact inquiries, SEO metadata, and Django Admin.

## Features

- Responsive home page with hero, skills, services, featured projects, and contact form
- Django Admin for editing projects, services, skills, and contact inquiries
- PostgreSQL configuration via `DATABASE_URL`
- REST API endpoints for projects, services, skills, and contact submissions
- DRF browsable API and pagination
- SEO title/description, canonical URL, Open Graph metadata, robots.txt, and sitemap
- WhiteNoise static file serving for straightforward deployment
- Demo content seeded by a management command
- Environment-based configuration; never commit `.env`

## Requirements

- Python 3.10+
- PostgreSQL 14+ (or another supported PostgreSQL version)
- pip and a virtual environment

## Local setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `DATABASE_URL` to your PostgreSQL credentials. Create the database and role, for example in `psql`:

```sql
CREATE USER portfolio_user WITH PASSWORD 'change-me';
CREATE DATABASE ujjal_portfolio OWNER portfolio_user;
```

Then run:

```powershell
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API root: http://127.0.0.1:8000/api/
- API projects: http://127.0.0.1:8000/api/projects/
- API services: http://127.0.0.1:8000/api/services/
- API skills: http://127.0.0.1:8000/api/skills/
- Sitemap: http://127.0.0.1:8000/sitemap.xml
- Robots: http://127.0.0.1:8000/robots.txt

## Linux/macOS setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and create the PostgreSQL database/user first.
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver
```

## REST API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/` | API endpoint index |
| GET | `/api/projects/` | List published projects |
| GET | `/api/projects/{id}/` | Project details |
| GET | `/api/services/` | List services |
| GET | `/api/skills/` | List skills |
| POST | `/api/contact/` | Submit a contact inquiry |

Example contact payload:

```json
{
  "name": "A Customer",
  "email": "customer@example.com",
  "subject": "Website project",
  "message": "I would like to discuss a new website."
}
```

The contact endpoint validates and stores inquiries. It does not send email by default; configure an email backend if you want notification emails. Apply rate limiting at the reverse proxy or add a production throttling policy before exposing it publicly.

## Continuous integration

GitHub Actions runs on pushes to `main` and pull requests. The workflow installs `requirements.txt` with pip, checks the Django configuration and migrations, and runs the Django test suite.

## Deploy on Render

This repository includes a Render Blueprint for a free web service. It uses an external PostgreSQL database so your data is not tied to Render's temporary free database. The free web service may spin down when idle.

1. Push this repository to GitHub and create a new Blueprint in the Render dashboard from the repository.
2. Set the Blueprint's `DATABASE_URL` to your PostgreSQL connection string. The database name can be `ujjalportfolio_db`; keep the complete URL private and do not commit it.
3. Set `DJANGO_ALLOWED_HOSTS` to the Render hostname (and any custom domains), and `SITE_URL` to the canonical HTTPS URL.
4. Optionally set `CONTACT_EMAIL`. Render generates `DJANGO_SECRET_KEY`; the Blueprint sets `DJANGO_DEBUG=False`.

The service collects static files during build and applies migrations on startup. The database provider must allow connections from Render and support SSL. After deployment, create an admin user using the service's Shell with `python manage.py createsuperuser`.

## Customization

1. Sign in to `/admin/`.
2. Update project and service records, skill levels, and contact details.
3. Change the hero copy and social links in `templates/core/home.html`.
4. Set `SITE_URL` to your production HTTPS URL.
5. Update `CONTACT_EMAIL` and add a real contact address/social profile.
6. Review SEO metadata and `robots.txt` before launch.

Demo projects are illustrative portfolio entries. Replace their descriptions, URLs, and claims with your own real projects before publishing.

## Production checklist

- Set `DJANGO_DEBUG=False`
- Use a strong random `DJANGO_SECRET_KEY`
- Set `DJANGO_ALLOWED_HOSTS` to your real domains
- Use a production PostgreSQL database and private credentials
- Set `SITE_URL=https://your-domain.example`
- Terminate HTTPS at your host/proxy and configure secure cookies/HSTS there
- Run `python manage.py check --deploy`
- Run `python manage.py collectstatic`
- Use Gunicorn behind a production web server/reverse proxy
- Back up PostgreSQL and protect admin access
- Configure contact-form spam protection and API throttling
