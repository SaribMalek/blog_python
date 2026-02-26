# Blog Website (Django + MySQL 5.7)

## Features
- User signup/login/logout
- Post CRUD (create, read, update, delete)
- Comments on each post

## Setup
1. Create and activate a virtual environment.
2. Install packages:
   pip install -r requirements.txt
3. Create MySQL database in phpMyAdmin or MySQL shell:
   CREATE DATABASE blog_website_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
4. Use values from `.env.example` in your environment.
5. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
6. Start server:
   python manage.py runserver

## URLs
- Home: /
- Signup: /signup/
- Login: /login/
- Admin: /admin/
