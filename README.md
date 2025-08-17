# Django REST API

A Django project with a simple REST API for managing entries.

## Features
- GET all entries
- POST new entry
- Class-based and function-based views
- In-memory data store for demonstration

## Usage
1. Add `views.py` to your Django app.
2. Add the provided URL patterns to your `urls.py`.
3. Run your Django server:
   ```
   python manage.py runserver
   ```
4. Test endpoints:
   - `GET /api/all/` to list all entries
   - `POST /api/add/` to add an entry (JSON: `{ "name": "Name", "score": 99 }`)
   - `GET /api/entries/` for class-based view

## Requirements
- Django

This is a minimal demonstration. For production, use a database and Django REST Framework.
