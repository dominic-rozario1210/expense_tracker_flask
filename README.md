# Expense Tracker - Flask + MySQL

## Project Overview

Expense Tracker is a web application built using Flask and MySQL that helps users manage their personal finances. The application allows users to register and log in securely, add income and expense transactions, edit and delete transactions, search and filter records, and monitor their financial status through a dashboard displaying total income, total expenses, and current balance.

## Features

### Authentication System

* User Registration
* User Login
* Secure Password Hashing using Werkzeug
* Session Management
* Logout Functionality

### Transaction Management

* Add Transactions
* View Transactions
* Edit Transactions
* Delete Transactions

### Dashboard Analytics

* Total Income Calculation
* Total Expense Calculation
* Current Balance Calculation

### Search and Filter

* Search Transactions by Category
* Filter Income and Expense Records

### User Interface

* Responsive Design
* Custom Authentication Pages
* Dashboard Styling with CSS
* Clean and User-Friendly Layout

## Technologies Used

### Backend

* Python
* Flask
* Flask Blueprints
* Werkzeug Security

### Database

* MySQL
* mysql-connector-python

### Frontend

* HTML5
* CSS3
* JavaScript
* Fetch API

### Tools

* Git
* GitHub
* VS Code / PyCharm

## Project Structure

expense-tracker/

├── app.py

├── database.py

├── routes/

│   ├── auth.py

│   └── transactions.py

├── templates/

│   ├── base.html

│   ├── login.html

│   ├── register.html

│   └── dashboard.html

├── static/

│   ├── css/

│   │   ├── auth.css

│   │   └── dashboard.css

│   └── js/

│       ├── login.js

│       ├── register.js

│       └── dashboard.js

└── requirements.txt

## Database Schema

### Users Table

```sql
CREATE TABLE users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

### Transactions Table

```sql
CREATE TABLE transactions(
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    type ENUM('income','expense') NOT NULL,
    description TEXT,
    transaction_date DATE NOT NULL,
    FOREIGN KEY(user_id)
    REFERENCES users(id)
    ON DELETE CASCADE
);
```

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a .env file and add:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=expense_tracker
SECRET_KEY=your_secret_key
```

### Run the Application

```bash
python app.py
```

## Learning Outcomes

Through this project, I learned:

* Flask Application Development
* User Authentication and Authorization
* Session Management
* Password Hashing
* CRUD Operations
* REST-style API Development
* Fetch API Integration
* MySQL Database Integration
* Flask Blueprints
* Template Inheritance
* Frontend and Backend Integration

## Screenshots

### Login Page
![Login](screenshots/login.png)

### Register Page
![Register](screenshots/register.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### transactions
![transactions](screenshots/transactions.png)

## Future Improvements

* Monthly Reports
* Charts and Graphs
* Budget Planning
* Export to PDF
* Export to Excel
* Email Notifications

## Author

Dominic Rozario E

Python Flask Backend Developer (Fresher)

## License

This project is created for educational and portfolio purposes.
