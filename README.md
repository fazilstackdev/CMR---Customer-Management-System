# CMR - Customer Management System

A Django-based web application for managing customers, products, and orders. This system allows users to register, log in, and manage customer relationships, products, and order statuses through an intuitive dashboard.

## Features

- **User Authentication**: Secure registration and login system with role-based access.
- **Customer Management**: Add, view, and manage customer profiles with contact information and profile pictures.
- **Product Management**: Create and categorize products (Indoor/Outdoor) with pricing and descriptions.
- **Order Management**: Track orders with statuses (Pending, Out for Delivery, Delivered) and associate them with customers and products.
- **Dashboard**: Overview of customers, orders, and recent activities.
- **Filtering**: Use Django filters to search and filter orders and customers.
- **Admin Panel**: Built-in Django admin for advanced management.
- **Responsive UI**: Uses Bootstrap and widget tweaks for a clean, responsive interface.

## Technologies Used

- **Backend**: Django 5.0.4
- **Database**: SQLite (default), can be configured for PostgreSQL/MySQL
- **Frontend**: HTML, CSS, Bootstrap (via widget tweaks)
- **Additional Libraries**:
  - `django-widget-tweaks==1.5.0`: For form rendering enhancements
  - `django-filter==24.2`: For advanced filtering
  - `Pillow==10.3.0`: For image handling (profile pictures)
- **Python Version**: 3.8+ (recommended)

## Project Structure

```
cmr/
├── accounts/                 # Main app for user management and core functionality
│   ├── migrations/           # Database migrations
│   ├── models.py             # Customer, Product, Order, Tag models
│   ├── views.py              # Views for registration, login, dashboard, CRUD operations
│   ├── forms.py              # Custom forms for orders, users, customers
│   ├── filters.py            # Django filters for orders
│   ├── decorators.py         # Custom decorators for authentication and permissions
│   ├── urls.py               # URL patterns for the app
│   └── templates/            # HTML templates
├── cmr/                      # Django project settings
│   ├── settings.py           # Project configuration
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── static/                   # Static files (CSS, JS, images)
├── static1/                  # Additional static files
├── db.sqlite3                # SQLite database
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/cmr.git
   cd cmr
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/` in your browser.

## Usage

- **Registration/Login**: New users can register, existing users log in.
- **Dashboard**: After login, view summary of customers and orders.
- **Manage Customers**: Add/edit customer details, upload profile pictures.
- **Manage Products**: Create products with categories and tags.
- **Manage Orders**: Create orders linked to customers, update statuses.
- **Filtering**: Use filters on order pages to search by customer, status, etc.
- **Admin Panel**: Access `/admin/` with superuser credentials for full control.

## Screenshots

(Add screenshots here if available, e.g., dashboard, login page)

## Contributing

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

- **Developer**: [Your Name]
- **Email**: [your.email@example.com]
- **GitHub**: [https://github.com/yourusername](https://github.com/yourusername)

## Future Enhancements

- Add email notifications for order updates.
- Integrate payment gateways.
- Add reporting and analytics dashboard.
- Mobile app version using Django REST Framework.
