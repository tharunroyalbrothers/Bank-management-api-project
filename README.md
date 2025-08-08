## Bank Management API (Django + DRF)

A Django REST Framework project for managing bank accounts and transactions with user authentication (register, login, logout, update, delete).
Some user must be logged in before performing any banking actions such as account creation, deposit, withdrawal, update, delete, or transaction viewing.

## Features

- User authentication system (`login` app)
  - Register (Required details username, strong password, unique email,unique phone number)
  - Login (should enter the username and password which was created while regestering)
  - Logout (Some user should be logged in before logout)
  - Update profile (username,email and phone number can be updated by logging in)
  - Delete account (Some user should be logged in before delete)
- Bank management (`bank_api` app)
  - (IMPORTANT NOTE:- Some user must be logged in before performing any actions below)
  - Create bank account (Required details name, unique phone number, age, unique email, initial deposit)
  - View transaction history (Enter account number to get all transactions related to that account.)
  - Update account details (Name, age, email, and phone number can be updated for desired account.)
  - Delete bank account (Enter account number of desired account to delete it.)
  - Deposit money (Enter amount to deposit into given account number.)
  - Withdraw money (Enter amount to withdraw from given account number (must have sufficient balance).)
- PostgreSQL database integration
- Custom permission messages for unauthenticated users
- Swagger API Documentation (via `drf-yasg`)

---

## Name format

- Name cant be empty or can not contain special characters.
- Accepts alphabetics and periods(.)
- Before and after every period(.) there must be an alphabetic.

## Age format

- Age must be positive interger always.
- Age is constrained from 1 to 99 only here.

## Initial Balance Format

- Must be a positive number.
- Zero or negative balances are not allowed at account creation.

## Email format

- Perfect email with all validations of email.
- Must be unique per account holder.

## Phone number format

- Accepts all the Indian phone numbers whose length is 10.
- Must be unique per account holder.

## Deposit amount format

- Must be a positive number.
- Zero or negative balances are not allowed at account creation.

## Withdraw amount format

- Must be a positive number.
- Zero or negative balances are not allowed at account creation.
- Withdraw amount can't be greater than the account balance.

---

## How to Run

- Ensure you have **Python 3.x** installed on your system.
- Ensure you have **Django 5.2.4** installed on your system.
- Ensure you have some app for PostgreSQL like PGAdmin.
- Download or clone this repository.
- Navigate to the project directory in the terminal.
- Run the local server.

---

## Install required dependencies:

- pip install -r requirements.txt
- python manage.py makemigrations
- python manage.py migrate
- python manage.py createsuperuser
- python manage.py runserver

## API Documentation:

- Swagger UI is available at
  - http://127.0.0.1:8000/swagger/
- Redoc is available at
  - http://127.0.0.1:8000/redoc/
