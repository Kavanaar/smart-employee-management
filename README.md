# Smart Employee Management System

A web-based Employee Management System developed using Django and MySQL to manage employee records through a simple and user-friendly interface.

## Features

- User login and logout
- Admin and employee role-based access
- Department management
- Add, view, update and delete employee profiles
- Search employees by ID, username, department and designation
- Employee status management
- Form validation
- Responsive user interface

## Technologies Used

- **Frontend:** HTML, CSS
- **Backend:** Python, Django
- **Database:** MySQL
- **Version Control:** Git and GitHub
- **Development Tool:** Visual Studio Code

## Database Models

- User – Stores account information and user roles.
- Department – Stores department details.
- Employee – Stores employee and professional information.

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a MySQL database and configure the required environment variables.
5. Run `python manage.py migrate`.
6. Create an administrator using `python manage.py createsuperuser`.
7. Start the application using `python manage.py runserver`.
8. Open `http://127.0.0.1:8000/login/` in your browser.

## Learning Outcomes

- Django MVT architecture
- CRUD operations
- Database relationships
- User authentication and authorization
- Django ORM and forms
- MySQL database integration

## Project Scope

This project is developed for learning and portfolio purposes. Deleting an employee profile does not automatically remove the associated login account.

## Author

Kavana A R

Computer Science and Engineering Graduate