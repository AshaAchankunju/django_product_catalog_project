# Product Catalog – Django Project


A Django application that allows users to search and filter products by description, category, and tags. This project demonstrates model relationships (ForeignKey, ManyToMany) and complex QuerySet filtering.

## Features
* **Search:** Find products by keywords in their descriptions.
* **Category Filter:** View products belonging to a specific category.
* **Tag Filter:** Filter products using multiple tags simultaneously.
* **Admin Dashboard:** admin interface for data management.

## Tech Stack
- Python 3.11.9
- Django 3.2
- SQLite (default database)
- HTML & CSS

---

## Setup Instructions

### 1. Clone the repository
git clone https://github.com/AshaAchankunju/django_product_catalog.git

### 2. Navigate into the project
cd product_catalog

### 3. Create virtual environment
python -m venv venv

### 4. Activate virtual environment
Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

### 5. Install dependencies
pip install -r requirements.txt

### 6. Run migrations
python manage.py migrate

### 7. Run server
python manage.py runserver

Open browser:
http://127.0.0.1:8000/

---

## Assumptions
- SQLite is used for simplicity.
- No authentication system is implemented.
- Admin panel can be accessed at /admin.
   # Accessing the Django Admin Panel
     python manage.py createsuperuser
