# Docker / docker-compose for Digital Warranty Locker

Quick steps to run locally using Docker Compose:

1. Build and start services:

```bash


```

2. The web app will be available at http://127.0.0.1:8000

Notes:
- The compose file uses Postgres for the database and sets DATABASE_URL accordingly.
- You may need to adjust `DATABASE_URL` or other env vars for production.
- In production replace `gunicorn` command and add a proper process manager, static file serving, and HTTPS.
