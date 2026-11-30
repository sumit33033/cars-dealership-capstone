# Cars Dealership – Full-Stack Development Capstone

**Repository:** `cars-dealership-capstone`  
**Project:** Cars Dealership – Full-Stack Development Capstone

A Django-based dealership directory and review demo with a React registration component, dealership and review APIs, admin panel, demo data, sentiment keyword classification, Dockerfile and GitHub Actions CI configuration.

> Project is a demo implementation. It is **not** a verified IBM lab deployment. Example dealer and contact data are fictional. Sentiment is a basic keyword classifier, not a production NLP service.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate --run-syncdb
python manage.py seed_demo
DJANGO_DEBUG=1 python manage.py runserver
```

Open http://127.0.0.1:8000/ . Create an admin account with `python manage.py createsuperuser`.

## Endpoints

- `GET /api/dealers/`
- `GET /api/dealers/1/`
- `GET /api/dealers/state/Kansas/`
- `GET /api/dealers/1/reviews/`
- `GET /api/carmakes/`
- `POST /api/register/`, `/api/login/`, `/api/logout/`, `/api/reviews/`, `/api/analyze-review/`

## Notes

Authentication and write endpoints use Django CSRF protection. The React registration component is provided as source but is not compiled or mounted into the Django-rendered site. Use the Django pages for a working basic UI. Production deployment requires a real host, secret key, host configuration, and database persistence.
