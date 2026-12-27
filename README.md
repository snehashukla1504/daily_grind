# ☕ The Daily Grind Café

*A little coffee, a little creativity, and a place that feels like home.*

## About the Project

**The Daily Grind Café** is a fictional café website being developed as a personal full-stack web development project.

The idea is to create a distinctive café experience online, with an artistic, homely and vintage-inspired visual identity. Beyond the frontend, this project will serve as a practical way to learn backend development using Django.

The goal is to build a complete website while understanding how its frontend, backend, database and administrative features work together.

## Project Goals

- Build a visually distinctive, responsive café website.
- Practise HTML, CSS and JavaScript through a real-world-style project.
- Learn Django by implementing actual backend functionality.
- Understand database operations, forms, validation and CRUD operations.
- Build a functional reservation and enquiry system.
- Develop a project suitable for a developer portfolio.

## Planned Features

### Frontend
- [ ] Home page with an original visual identity.
- [ ] Online menu with food and beverage categories.
- [ ] About page introducing the café.
- [ ] Table reservation page.
- [ ] Contact and customer enquiry page.
- [ ] Responsive navigation and mobile-friendly layouts.
- [ ] Interactive elements and form validation.

### Backend — Django
- [ ] Django project and app setup.
- [ ] Database models for menu items and categories.
- [ ] Dynamic menu retrieved from the database.
- [ ] Table reservation functionality.
- [ ] Customer enquiry management.
- [ ] Django Admin dashboard.
- [ ] Form handling and server-side validation.

### Future Enhancements
- [ ] Online ordering system.
- [ ] Shopping cart.
- [ ] Order management.
- [ ] Payment gateway integration.

## Tech Stack

| Technology | Purpose |
|---|---|
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Python | Backend programming |
| Django | Backend framework |
| SQLite | Development database |
| Git & GitHub | Version control |

## Project Structure

```text
daily_grind/
│
├── cafe/
│   ├── templates/cafe/
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── about.html
│   │   ├── reservations.html
│   │   └── contact.html
│   ├── static/cafe/
│   │   ├── css/style.css
│   │   ├── js/script.js
│   │   ├── js/menu.js
│   │   └── assets/
│   │       ├── images/
│   │       └── icons/
│   ├── views.py
│   ├── urls.py
│   ├── models.py
│   └── admin.py
├── config/
├── manage.py
├── assets/images/  # original image files retained
├── README.md
└── .gitignore
```

The original image files remain in `assets/images/`; Django serves their unchanged copies from `cafe/static/cafe/assets/images/`.

## Development Roadmap

| Phase | Focus | Status |
|---|---|---|
| 1 | Project setup and folder structure | Completed |
| 2 | Visual identity and frontend planning | In Progress |
| 3 | Frontend development | Upcoming |
| 4 | Frontend testing and refinement | Upcoming |
| 5 | Django fundamentals and setup | Upcoming |
| 6 | Database and backend integration | Upcoming |
| 7 | Testing and deployment | Upcoming |

## Learning Objectives

This project is also a hands-on learning exercise. I intend to understand and implement:

- Django's MVT architecture.
- URL routing and views.
- Models and database relationships.
- Django templates and static files.
- GET and POST requests.
- Form validation and CRUD operations.
- Django Admin.

## Project Status

**Currently in development.**

The initial frontend folder structure is complete. The visual identity and frontend implementation are the next steps.

## Note

This is a fictional café created for educational and portfolio purposes. Its menu, business information and other sample content will be illustrative.

---

**Built with curiosity, coffee, and code. ☕**
