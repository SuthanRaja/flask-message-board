# Django Blog & Flask Message Board Assignment

This repository contains two complete Python web applications demonstrating different frameworks and features.

## Exercise 1: Django Blog

A personal blog application built with Django featuring post creation, editing, commenting, drafts, publishing, and version control.

### Features
- User authentication and authorization
- Create, read, update, delete (CRUD) operations for blog posts
- Draft and publish functionality
- Comment system
- Version control and rollback using django-reversion
- Statistics visualization with Chart.js
- Responsive Bootstrap UI
- Admin interface

### Setup Instructions

1. **Create Virtual Environment**
   ```bash
   cd django_blog
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

5. **Access Application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### Key Files Structure
```
django_blog/
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── blog/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html
│   ├── blog/
│   └── registration/
├── static/
├── manage.py
└── requirements.txt
```

## Exercise 2: Flask Message Board

A message board application built with Flask featuring CRUD operations, draft/publish support, history tracking, and admin panel.

### Features
- User authentication with Flask-Login
- Message CRUD operations
- Draft and publish functionality
- Simple version history and rollback
- Admin panel using Flask-Admin
- Statistics API with Chart.js visualization
- Responsive Bootstrap UI

### Setup Instructions

1. **Create Virtual Environment**
   ```bash
   cd flask_message_board
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Application**
   ```bash
   python app.py
   ```

4. **Access Application**
   - Main site: http://127.0.0.1:5000/
   - Admin panel: http://127.0.0.1:5000/admin/
   - Login credentials: admin / admin123

### Key Files Structure
```
flask_message_board/
├── app.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── message_detail.html
│   ├── message_form.html
│   ├── my_messages.html
│   ├── message_history.html
│   └── login.html
├── static/
└── requirements.txt
```

## Features Comparison

| Feature | Django Blog | Flask Message Board |
|---------|-------------|-------------------|
| Framework | Django 4.2 | Flask 2.3 |
| ORM | Django ORM | SQLAlchemy |
| Authentication | Django Auth | Flask-Login |
| Admin Interface | Django Admin | Flask-Admin |
| Version Control | django-reversion | Custom History Model |
| Forms | Django Forms | WTForms |
| Templates | Django Templates | Jinja2 |

## Screenshots to Capture

### Django Blog
1. **Homepage** - List of published blog posts with statistics chart
2. **Post Detail** - Individual post view with comments
3. **Admin Panel** - Django admin interface showing posts and users
4. **Post History** - Version control and rollback interface
5. **Mobile View** - Responsive design on mobile device

### Flask Message Board
1. **Homepage** - List of published messages with statistics chart
2. **Message Detail** - Individual message view
3. **Admin Panel** - Flask-Admin interface
4. **Message History** - Version history and rollback interface
5. **Mobile View** - Responsive design on mobile device

## API Endpoints

### Django Blog
- `GET /api/stats/` - Returns JSON with blog statistics

### Flask Message Board
- `GET /api/stats` - Returns JSON with message board statistics

## Version Control & Rollback

### Django Implementation
- Uses `django-reversion` package
- Automatic version tracking with middleware
- Complete object history with user attribution
- One-click rollback functionality

### Flask Implementation
- Custom `MessageHistory` model
- Manual history creation on updates
- Simple rollback by copying historical data
- User-specific history tracking

## Testing Instructions

### Django Blog
1. Create a superuser account
2. Login and create several blog posts
3. Test draft/publish functionality
4. Add comments to posts
5. Test version history and rollback
6. Verify statistics API endpoint
7. Test responsive design on mobile

### Flask Message Board
1. Login with admin/admin123
2. Create several messages
3. Test draft/publish functionality
4. Test edit and history features
5. Test rollback functionality
6. Access admin panel
7. Verify statistics API endpoint
8. Test responsive design on mobile

## Deployment Options

### Local Development
Both applications are configured for local development with SQLite databases.

### Heroku Deployment (Optional)
1. Create `Procfile` for each app
2. Configure production settings
3. Set environment variables
4. Deploy using Git

## Grading Checklist

### Technical Requirements (40 points)
- [ ] Django blog with all CRUD operations (10 points)
- [ ] Flask message board with all CRUD operations (10 points)
- [ ] Authentication system in both apps (10 points)
- [ ] Version control/rollback functionality (10 points)

### UI/UX Requirements (30 points)
- [ ] Bootstrap responsive design (10 points)
- [ ] Chart.js statistics visualization (10 points)
- [ ] Mobile-friendly interface (10 points)

### Features Implementation (20 points)
- [ ] Draft/publish functionality (10 points)
- [ ] Admin interfaces (10 points)

### Documentation & Code Quality (10 points)
- [ ] Complete README with setup instructions (5 points)
- [ ] Clean, well-organized code structure (5 points)

### Bonus Points (10 points)
- [ ] Additional features or improvements (5 points)
- [ ] Deployment configuration (5 points)

## Notes on Implementation

### Django Approach
- Leverages Django's built-in features extensively
- Uses class-based views for cleaner code organization
- Implements proper Django patterns and conventions
- django-reversion provides robust version control

### Flask Approach
- More manual configuration but greater flexibility
- Uses Flask extensions for additional functionality
- Custom implementation of history tracking
- Flask-Admin provides quick admin interface

Both applications demonstrate different philosophies: Django's "batteries included" approach versus Flask's minimalist, extensible design.

## Common Issues & Solutions

1. **Virtual Environment**: Always activate virtual environment before running
2. **Database Migrations**: Run migrations after model changes in Django
3. **Static Files**: Ensure static files are properly configured
4. **Port Conflicts**: Django runs on 8000, Flask on 5000 by default
5. **Dependencies**: Install exact versions from requirements.txt

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Chart.js Documentation](https://www.chartjs.org/docs/)