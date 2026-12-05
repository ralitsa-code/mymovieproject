# MyMovie – Movie Sharing Platform

## Project Overview

MyMovie is a Django-based web application for discovering, sharing, and reviewing movies.

Registered users can submit movies, write reviews, manage their favorite movies, and maintain a personal watchlist. Submitted content follows a moderation workflow before becoming publicly available.

**Live Application:**  
https://mymovie-app-d8fheshggndshwe3.austriaeast-01.azurewebsites.net

**GitHub Repository:**  
https://github.com/ralitsa-code/mymovieproject

## Features

### Accounts
- Custom user model with email-based authentication.
- User registration, login, and logout.
- User profiles with personal information and profile pictures.
- Automatic profile creation when a new user registers.
- New users are automatically added to the `Members` group.
- An email notification is sent when a profile is created.

### Movies
- Browse approved movies.
- View movie details.
- Submit new movies.
- Edit and delete movies according to user permissions.
- Add and manage genres, actors, and directors.
- Movie submissions use a moderation workflow.
- Search movies by title.
- Sort movies by release year.
- Clickable movie posters for quick access to movie details.

### Reviews
- Registered users can submit movie reviews.
- Reviews include a rating from 1 to 5.
- Each user can submit only one review per movie.
- Review forms validate submitted data.
- A background task sends an email notification when a new review is submitted.

### Favorites and Watchlist
- Add and remove movies from favorites.
- Maintain a personal watchlist.
- Each user has their own favorites and watchlist.
- Redirect to the respective list after adding a movie to favorites or watchlist.

### Content Moderation

The application uses three content statuses:
- Pending
- Approved
- Rejected

Moderators can review submitted content and change its status through the Django Admin panel.

### Django Admin

The project uses Django Unfold to customize the administration interface.

Two user groups are configured with different permissions:

**Members**
- Can view movies, genres, directors, and actors in the admin panel.

**Moderators**
- Can view and change movies, genres, directors, and actors.

Users who need access to the Django Admin panel must also have staff status.

**Group Configuration**

The `Members` group is created automatically when a user registers for the first time.

The `Moderators` group must be created manually through the Django Admin panel. The required view and change permissions for movies, genres, directors, and actors must then be assigned to this group.

Users who need access to the Django Admin panel must have `is_staff=True`.

## REST API

The project includes a Django REST Framework endpoint for retrieving approved movies.

**Movies endpoint:** `/api/movies/`

The endpoint is publicly accessible and returns approved movies.

### API Documentation

- **OpenAPI Schema:** `/api/schema/`
- **Swagger UI:** `/api/schema/swagger-ui/`
- **ReDoc:** `/api/schema/redoc/`

Production documentation:

- https://mymovie-app-d8fheshggndshwe3.austriaeast-01.azurewebsites.net/api/schema/swagger-ui/
- https://mymovie-app-d8fheshggndshwe3.austriaeast-01.azurewebsites.net/api/schema/redoc/

## Technologies

- Python 3.14
- Django 6.1.3
- PostgreSQL
- Django REST Framework
- drf-spectacular
- Django Unfold
- Celery
- Redis
- Pillow
- WhiteNoise
- Azure Blob Storage
- Azure App Service
- Gunicorn
- GitHub Actions

## Project Structure

The project is organized into five Django applications:

- `accounts` – custom user model, authentication, profiles, and account-related functionality.
- `movies` – movies, genres, actors, directors, and movie-related functionality.
- `reviews` – movie reviews, ratings, and asynchronous review notifications.
- `favorites` – users' favorite movies.
- `watchlist` – personal movie watchlists.

The main Django project package is `mymovie`.

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/ralitsa-code/mymovieproject.git
cd mymovieproject
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory, next to `manage.py`.

Example configuration:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
DB_SSLMODE=prefer

CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=localhost
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_PORT=587
EMAIL_USE_TLS=False
COMPANY_EMAIL=your-company-email@example.com
```

**Environment variables:**

- `SECRET_KEY` – Django secret key.
- `DEBUG` – enables or disables Django debug mode. Use `True` for local development and `False` in production.
- `ALLOWED_HOSTS` – comma-separated list of allowed hostnames.
- `CSRF_TRUSTED_ORIGINS` – comma-separated list of trusted origins.
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` – PostgreSQL connection settings.
- `DB_SSLMODE` – PostgreSQL SSL connection mode. Defaults to `prefer`.
- `CELERY_BROKER_URL` – Redis broker connection URL.
- `CELERY_RESULT_BACKEND` – Redis result backend URL.
- `EMAIL_BACKEND` – Django email backend.
- `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_PORT`, `EMAIL_USE_TLS` – email server configuration.
- `COMPANY_EMAIL` – recipient address for application notifications and sender address for profile creation emails.

The example uses Django's console email backend. Emails are printed in the terminal instead of being delivered to real email accounts. Configure a real email provider if email delivery is required.

**Important:** PostgreSQL and Redis must be available for the corresponding application services. Replace the example values with your own configuration. Never commit your real `.env` file or production credentials to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application at `http://127.0.0.1:8000/`.

## Background Tasks and Email Notifications

The project uses Celery with Redis as the message broker for asynchronous tasks.

The `send_review_notification` task retrieves a review and sends an email containing the user, movie, rating, and review text to the configured company email address.

To start a local Celery worker on Windows:

```bash
celery -A mymovie worker --loglevel=info --pool=solo
```

Make sure Redis is running and the Celery environment variables are configured.

## Static and Media Files

- Static files are served using WhiteNoise with compressed manifest storage.
- Uploaded media files are stored locally during development.
- The production configuration uses Azure Blob Storage for media files.
- Azure authentication is configured using the App Service managed identity.

## Running Tests

The project contains test modules in all five Django applications.

Run the test suite with:

```bash
python manage.py test
```

## Production Deployment

The application is deployed to **Microsoft Azure App Service**.

Production infrastructure includes:

- Azure App Service – Django application hosting.
- Azure Database for PostgreSQL – database hosting.
- Azure Blob Storage – media file storage.
- Upstash Redis – Celery message broker.
- Azure WebJob – continuous Celery worker.
- GitHub Actions – automated deployment workflow.

Deployment is configured through GitHub Actions using Azure OpenID Connect (OIDC) authentication.

Production configuration is managed through environment variables in Azure App Service.

**Live Application:**  
https://mymovie-app-d8fheshggndshwe3.austriaeast-01.azurewebsites.net

## Evaluation Accounts

The following accounts are provided for project evaluation.

### Regular User

- **Email:** `user@user.com`
- **Password:** `1passuser`

Use this account to explore regular user functionality, including movie browsing, reviews, favorites, and watchlist management.

### Moderator

- **Email:** `test@test.com`
- **Password:** `1passtest`

Use this account to access the Django Admin panel and test content moderation functionality.

**Admin URL:**  
https://mymovie-app-d8fheshggndshwe3.austriaeast-01.azurewebsites.net/admin/

## License

This project was developed as an individual educational project for the SoftUni Django Advanced course.