# Food Donation Hub - Django Version

Your Flask project has been successfully converted to Django! 🎉

## Project Structure

```
food_donate_hub/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Git ignore file
├── db.sqlite3                         # Database file (auto-generated)
│
├── food_donate_hub/                   # Main project folder
│   ├── __init__.py
│   ├── settings.py                    # Django configuration
│   ├── urls.py                        # Main URL routing
│   ├── wsgi.py                        # WSGI configuration
│
├── donations/                         # Django app for donations
│   ├── migrations/                    # Database migrations
│   ├── __init__.py
│   ├── admin.py                       # Django admin configuration
│   ├── apps.py                        # App configuration
│   ├── models.py                      # Database models
│   ├── urls.py                        # App URL routing
│   ├── views.py                       # View functions
│   └── tests.py                       # Test file
│
├── templates/                         # HTML templates
│   └── donations/
│       ├── base.html                  # Base template
│       ├── donate.html                # Donation form
│       ├── list.html                  # Donations list view
│       └── success.html               # Success page
│
├── static/                            # Static files (CSS, JS)
│   └── food/                          # Uploaded images
│
└── media/                             # User uploads directory (auto-created)
```

## Features

✅ **Donation Form** - Users can donate food with details
✅ **Image Upload** - Upload food images with preview
✅ **Donation List** - View all donations with filters
✅ **Status Tracking** - Track donation status (Pending, Approved, Rejected)
✅ **Django Admin** - Manage donations through Django admin panel
✅ **Responsive Design** - Mobile-friendly interface
✅ **SQLite Database** - Built-in database support

## Key Improvements from Flask

1. **Models** - Proper ORM with Django models instead of raw SQL
2. **Admin Panel** - Built-in Django admin for managing donations
3. **Security** - CSRF protection, secure file handling
4. **Templates** - Template inheritance for better code organization
5. **Static Files** - Proper static file handling
6. **Scalability** - Better structure for larger projects

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations (already done)
```bash
python manage.py migrate
```

### 3. Create Admin User
```bash
python manage.py createsuperuser
```

### 4. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: http://localhost:8000

## URLs

- `http://localhost:8000/` - Donation form
- `http://localhost:8000/success/` - Success page (after donation)
- `http://localhost:8000/donations/` - View all donations
- `http://localhost:8000/admin/` - Django admin panel

## Database Models

### Donation Model
```python
- food (CharField)          # Food name
- qty (CharField)           # Quantity
- time (DateTimeField)      # Pickup time
- location (CharField)      # Pickup location
- image (ImageField)        # Food image
- status (CharField)        # Status: Pending, Approved, Rejected
- created_at (DateTimeField) # Creation timestamp
```

## Admin Panel Features

After creating a superuser, you can:
- Add/Edit/Delete donations
- Change donation status
- Filter by status and time
- Search by food or location

## Customization Tips

### Add Models
Edit `donations/models.py` and run:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Add Views
Edit `donations/views.py` and add URL patterns to `donations/urls.py`

### Customize Templates
Edit files in `templates/donations/` - they use Bootstrap-like styling

### Add Static Files
Place CSS/JS files in `static/` directory

## Production Deployment

For production, consider:
1. Set `DEBUG = False` in settings.py
2. Configure a proper database (PostgreSQL recommended)
3. Use Gunicorn or another WSGI server
4. Set up environment variables for sensitive data
5. Collect static files: `python manage.py collectstatic`

## Troubleshooting

**Port already in use?**
```bash
python manage.py runserver 8001
```

**Reset database?**
```bash
rm db.sqlite3
python manage.py migrate
```

**Clear migrations?**
Delete all files in `donations/migrations/` except `__init__.py`, then:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

Enjoy your Django project! 🚀
