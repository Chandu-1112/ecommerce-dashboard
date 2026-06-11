# E-Commerce Dashboard with AI Chatbot

## Overview

This project is an AI-powered E-Commerce Analytics Dashboard built using Streamlit, MySQL, and Google Gemini AI.

The dashboard provides:

* Revenue analytics
* Order analytics
* Customer analytics
* Revenue by category visualization
* Recent orders table
* Natural language AI chatbot for querying business data

Users can ask questions in plain English, and the AI automatically converts them into SQL queries to retrieve insights from the database.

---

## Features

### KPI Dashboard

* Total Revenue
* Total Orders
* Total Customers

### Data Visualization

* Revenue by Product Category

### Order Monitoring

* Recent Orders Table

### AI Chatbot

Ask questions like:

* What are the top selling products?
* Which category generated the most revenue?
* Show customers from Hyderabad.
* How many orders were placed this month?

The chatbot converts questions into SQL queries using Google Gemini and executes them on the MySQL database.

---

## Tech Stack

* Python
* Streamlit
* MySQL
* Pandas
* Google Gemini API

---

## Database Schema
--> You can simply import ecommerce_database.sql

### customers

| Column      | Type    |
| ----------- | ------- |
| customer_id | INT     |
| name        | VARCHAR |
| city        | VARCHAR |
| signup_date | DATE    |

### products

| Column       | Type    |
| ------------ | ------- |
| product_id   | INT     |
| product_name | VARCHAR |
| category     | VARCHAR |
| price        | DECIMAL |

### orders

| Column      | Type |
| ----------- | ---- |
| order_id    | INT  |
| customer_id | INT  |
| order_date  | DATE |

### order_items

| Column        | Type |
| ------------- | ---- |
| order_item_id | INT  |
| order_id      | INT  |
| product_id    | INT  |
| quantity      | INT  |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Chandu-1112/ecommerce-dashboard.git
cd ecommerce-dashboard
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Secrets

Create:

```text
.streamlit/secrets.toml
```

Example:

```toml
GEMINI_API_KEY="your_api_key"

DB_HOST="localhost"
DB_USER="root"
DB_PASSWORD="password"
DB_NAME="ecommerce"
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Security Notes

* Never commit secrets.toml to GitHub.
* Keep API keys private.
* Only SELECT queries are allowed in the AI chatbot for safety.

---

## Future Improvements

* Download reports as Excel/PDF
* Interactive filters
* Time-series sales analysis
* Customer segmentation
* AI-generated business insights

---

## Author

Developed using Streamlit, MySQL, and Google Gemini AI.
