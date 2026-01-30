# IshemaLink API (Formative 1)

This repository contains a minimal Django + DRF scaffold for the IshemaLink formative assignment. It includes:

- Modular apps: `core`, `domestic`, `international`, `shipments`
- Custom user model with Rwanda-specific validators
- Async shipment status updates (simulated)
- Tariff caching endpoint
- Pagination for shipments

Quick start (local):

1. Create virtualenv and install:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run migrations and create superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

3. Run server:

```bash
python manage.py runserver
```

Async workers: This project uses asyncio background tasks created from async views to simulate a task queue. For production, replace with Celery/RQ. To run with Docker compose:

```bash
docker-compose build
docker-compose up
```

Run tests:

```bash
pytest -q
```

Reflection: see REFLECTION.txt
