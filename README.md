# Digital Warranty Locker

A Django web application for managing and tracking warranty documents. Upload warranty bills, set expiry dates, and organize your warranties with an intuitive dashboard. Track active and expired warranties at a glance.

## 🚀 Features

- **User Authentication**: Secure registration and login using Django's built-in auth system
- **Warranty Upload**: Upload warranty documents (PDF, JPG, PNG) with item name and expiry date
- **Smart Dashboard**: View active and expired warranties separated by status
- **Search & Filter**: Frontend filtering by warranty name and status
- **Edit & Delete**: Manage warranties with one-click edit and delete from dashboard menu
- **File Management**: Secure file storage with download access
- **Admin Panel**: Full admin interface for managing users and warranties
- **Docker Support**: Run locally with Docker and Docker Compose

## 📁 Project Structure

```
digital_warranty_locker/
├── locker_project/              # Main Django project
│   ├── __init__.py
│   ├── settings.py              # Django settings, database config
│   ├── urls.py                  # Main URL routing
│   ├── wsgi.py                  # WSGI application
│   └── celery.py                # Celery configuration (future)
│
├── warranty/                     # Django app for warranty management
│   ├── migrations/              # Database migrations
│   ├── templates/               # HTML templates
│   ├── models.py                # Warranty & User models
│   ├── views.py                 # Views for dashboard, upload, edit, delete
│   ├── forms.py                 # Forms for registration and uploads
│   ├── urls.py                  # App URL routing
│   ├── admin.py                 # Django admin configuration
│   └── tasks.py                 # Celery tasks (future)
│
├── templates/                   # Base and shared templates
│   ├── base.html                # Navigation and layout
│   ├── dashboard.html           # Main warranty dashboard
│   ├── edit_warranty.html       # Edit warranty form
│   ├── delete_warranty.html     # Delete confirmation
│   └── upload.html              # File upload form
│
├── static/                      # Static files
│   └── favicon.ico              # Favicon
│
├── media/                       # Local file storage (dev only)
│   └── warranties/              # Uploaded files
│
├── docker/                      # Docker configuration
│   └── entrypoint.sh            # Runs migrations on startup
│
├── Dockerfile                   # Docker image definition
├── docker-compose.yml           # Multi-container Docker setup
├── .dockerignore                # Files to exclude from Docker image
├── requirements.txt             # Python dependencies
├── manage.py                    # Django management script
└── README.md                    # This file
```

## 🔧 Local Setup (Without Docker)

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- SQLite (default, no install needed)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Yadnyesh13/Digital_Warranty_Locker.git
   cd digital_warranty_locker
   ```

2. **Create and activate virtual environment**
   ```bash
   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate

   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   # Follow the prompts to create an admin user
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Login with the superuser credentials you created

## 🐳 Running with Docker & Docker Compose

Docker allows you to run the entire application in isolated containers without installing dependencies manually.

### Prerequisites
- Docker Desktop (macOS, Windows) or Docker + Docker Compose (Linux)
- Download: https://www.docker.com/get-started

### Quick Start

1. **Build and start containers**
   ```bash
   docker compose up --build
   ```

2. **Access the application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

3. **Stop containers**
   ```bash
   # Keep data
   docker compose down

   # Remove all data (start fresh)
   docker compose down -v
   ```

### Docker Compose Services

The `docker-compose.yml` includes:

- **web**: Django application running on port 8000
- **db**: PostgreSQL database for persistent data storage
- **redis**: (Future) Message broker for background tasks

### Useful Docker Commands

```bash
# View live logs from all services
docker compose logs -f

# View logs from specific service
docker compose logs -f web      # Django app logs
docker compose logs -f db       # Database logs

# Run a command in the container
docker compose exec web sh      # Open shell in web container

# Run Django management commands
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py migrate

# Rebuild images after changing code
docker compose build --no-cache
docker compose up
```

## 📦 Dependencies

See `requirements.txt` for all dependencies. Key packages:

- **Django 4.2+**: Web framework
- **python-dotenv**: Environment variable management
- **django-storages**: Storage backend support
- **boto3**: (Future) AWS integration
- **celery**: (Future) Background task processing
- **redis**: (Future) Caching and message broker

## 🔐 Environment Variables

Create a `.env` file in the project root for local development (not committed to git):

```bash
# Django settings
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=1

# Database (optional, Docker sets this automatically)
DATABASE_URL=sqlite:///db.sqlite3

# Future: AWS and notifications
# AWS_ACCESS_KEY_ID=xxx
# AWS_SECRET_ACCESS_KEY=xxx
# AWS_SNS_TOPIC_ARN=xxx
```

## 🎯 Core Models

### User
- Django's built-in User model
- Username, email, password
- One-to-many relationship with warranties

### Warranty
- **item_name**: Name of the warranted item (e.g., "Laptop", "TV")
- **expiry_date**: When warranty expires
- **file**: Uploaded document (PDF, JPG, PNG)
- **user**: Owner of the warranty
- **uploaded_at**: Timestamp of upload
- **updated_at**: Timestamp of last edit

## 📝 Usage

### Register & Login
1. Click "Register" on homepage
2. Enter username, email, password
3. Login with your credentials

### Upload Warranty
1. Click "Upload" in navigation
2. Fill in item name and expiry date
3. Select warranty document file
4. Click "Upload"

### View Dashboard
1. Click "Dashboard"
2. See active warranties (green cards) and expired warranties (red cards)
3. Search by name or filter by status
4. Click download to access document

### Edit Warranty
1. Click three-dot menu (⋮) on any warranty card
2. Click "Edit"
3. Modify details and submit

### Delete Warranty
1. Click three-dot menu (⋮) on any warranty card
2. Click "Delete"
3. Confirm deletion

### Admin Panel
1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Manage users and warranties

## 🚀 Future Scope (Advanced Topics)

### Cloud Integration
- **AWS S3**: Store warranty files in cloud with private access
- **AWS SNS**: Email reminders 7 days and 1 day before expiry
- **AWS RDS**: Managed PostgreSQL database
- **AWS Lambda**: Serverless functions for notifications
- **AWS CloudWatch**: Monitoring, logging, and alerts

### Background Jobs & Notifications
- **Celery + Redis**: Background task processing
- **Celery Beat**: Scheduled tasks (daily expiry checks)
- **Email Notifications**: Automatic reminders to users
- **Webhook Support**: Third-party integrations

### Advanced Features
- **Bulk Upload**: CSV/Excel import for multiple warranties
- **Analytics Dashboard**: Warranty statistics and reports
- **CSV/PDF Export**: Download warranty summaries
- **Role-Based Access**: Different permission levels for admins/users
- **Multi-User Sharing**: Share warranties with family/colleagues
- **Mobile App**: Native iOS/Android applications

### DevOps & Deployment
- **CI/CD Pipeline**: GitHub Actions or GitLab CI
- **Kubernetes**: Container orchestration at scale
- **SSL/TLS**: HTTPS with Let's Encrypt
- **Load Balancing**: Handle high traffic with multiple servers
- **Database Replication**: Read replicas for scalability
- **Monitoring & Alerting**: Prometheus, Grafana, Sentry integration

### Testing & Quality
- **Unit Tests**: Model and view testing with pytest
- **Integration Tests**: End-to-end workflow testing
- **Load Testing**: Performance under high traffic
- **Security Scanning**: Automated vulnerability detection
- **Code Coverage**: Measure test coverage

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit changes (`git commit -m 'Add your feature'`)
4. Push to branch (`git push origin feature/your-feature`)
5. Open a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues, questions, or suggestions, please open a GitHub issue or contact the project maintainer.

---

**Happy warranty managing! 📋✨**