# Overview

The Trip Planner & Budget Estimator is a web application designed to help users organize travel expenses and estimate the total cost of a trip. I developed this project to strengthen my understanding of web application development, particularly how a Python backend can interact with HTML templates to process user input and generate dynamic content.

To run the application locally, first install Django using `pip install django`. Navigate to the project directory in the terminal and start the Django development server by running `python manage.py runserver`. Then open `http://127.0.0.1:8000/` in a web browser to access the home page.

The purpose of this application is to provide a simple way for travelers to enter estimated expenses, organize costs into categories, and calculate an overall trip budget. This project helped me practice building interactive web pages, processing form submissions, validating user input, and working with Django's URL routing and template system.

[Software Demo Video](http://youtube.link.goes.here)

# Web Pages

**Home Page:** The home page introduces the Trip Planner application and explains its purpose. It includes a navigation link that takes users to the trip planning form.

**Trip Planner Page:** This page contains an interactive form where users enter a destination and estimated expenses for activities, transportation, lodging, food, and other costs. The form uses POST requests to send the information to the Django backend. The page also uses Django's CSRF protection for form submissions.

**Trip Summary Page:** After the form is submitted, the application processes the user's information, validates the expense amounts, and calculates the total estimated budget. The summary page dynamically displays the destination, individual expense categories, and the final calculated total. Users can then return home or plan another trip.

# Development Environment

The application was developed using Visual Studio Code on macOS. Django's built-in development server was used to run and test the application locally. Git and GitHub were used for version control and source code hosting.

The primary programming language used was Python, with the Django web framework handling URL routing, request processing, form submissions, and dynamic page rendering. HTML was used to structure the web pages, and CSS was used to style the interface. Python's Decimal module was used to handle expense calculations accurately.

# Useful Websites

* [Django Documentation](https://docs.djangoproject.com/)
* [Python Documentation](https://docs.python.org/3/)
* [Visual Studio Code Documentation](https://code.visualstudio.com/docs)
* [GitHub Documentation](https://docs.github.com/)

# Future Work

* Add the ability to save trips so users can return to previously created budgets.
* Allow users to add multiple activities and individual expenses to a trip.
* Improve the visual design and add trip dates, estimated daily budgets, and additional planning features.