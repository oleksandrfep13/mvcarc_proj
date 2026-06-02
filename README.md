# Airline Ticket Booking System

## Description

Airline Ticket Booking System is a web application developed using Flask and PostgreSQL. The system allows users to browse available flights, book tickets, manage reservations, and perform ticket payments. An administrator can manage flights and view all bookings.

## Features

### User functionality

* Registration and login
* View available flights
* Search flights by destination city
* Book one or multiple seats on a flight
* Prevent booking already occupied seats
* Prevent booking flights after departure time
* View personal profile and booked tickets
* Pay for tickets
* Cancel reservations

### Administrator functionality

* View all flights
* Create new flights
* View all booked tickets
* Role-based access control

## Technologies

* Python
* Flask
* SQLAlchemy
* PostgreSQL
* Jinja2
* HTML
* CSS

## Database Structure

Main entities:

* Users
* Airports
* Flights
* Tickets

Relationships:

* One user can have many tickets.
* One flight can have many tickets.
* Airports are used as departure and arrival locations.

## Installation

### Clone repository

```bash
git clone <repository-url>
cd project
```

### Create virtual environment

```bash
python -m venv .venv
```

### Activate virtual environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/MacOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure database

Create PostgreSQL database and update connection settings in the project configuration.

### Run application

```bash
python run.py
```

Application will be available at:

```text
http://127.0.0.1:5000
```

## Test Administrator Account

Administrator account can be created using:

```bash
python create_admin.py
```

Default credentials:

Email:

```text
admin@test.com
```

Password:

```text
123456
```

## Project Architecture

The project follows MVC architecture:

```text
app/
├── controllers/
├── models/
├── templates/
├── services/
└── __init__.py
```

## Future Improvements

* Flight editing and deletion
* Ticket expiration system
* Payment simulation
* Flight statistics
* User management panel
* Email notifications
