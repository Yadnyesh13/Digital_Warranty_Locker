# Digital Warranty Locker

A small Django app to store warranty bills (PDF/JPG/PNG) in AWS S3 and track metadata in SQLite.

Features
- User registration and login (Django auth)
- Upload warranty files with item name and expiry date
- Files stored in AWS S3 via django-storages/boto3
- Metadata (filename, item name, expiry date, user) stored in SQLite
- Dashboard showing active and expired warranties

Quick setup
1. Create and activate a virtualenv (macOS zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set environment variables (required for S3 storage):

```bash
export DJANGO_SECRET_KEY='change-me'
export DJANGO_DEBUG=1
export AWS_ACCESS_KEY_ID='your-aws-access-key'
export AWS_SECRET_ACCESS_KEY='your-aws-secret'
export AWS_STORAGE_BUCKET_NAME='your-bucket-name'
export AWS_S3_REGION_NAME='us-east-1' # optional
```

If you don't set AWS variables, the app will fall back to local file storage (useful for development).

3. Run migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Run the dev server:

```bash
python manage.py runserver
```

5. Open http://127.0.0.1:8000/ to register, upload warranties, and view the dashboard.

Notes
- Files are uploaded using the default storage backend. When AWS env vars are set, files go to S3.
- Adjust AWS settings in `locker_project/settings.py` if you need custom behavior.