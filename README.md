Retail Sales & Customer Insights Dashboard

A data-driven web application built using Django, Pandas, Matplotlib, and Seaborn, providing interactive insights from retail sales data.


---

 Project Overview

The Retail Dashboard is a web-based analytics system that visualizes and summarizes key business insights from retail sales data.
Users can explore sales performance, profit trends, and regional insights through interactive, auto-generated charts.

It uses Exploratory Data Analysis (EDA) techniques to help retailers identify top-performing categories, profitable regions, and monthly sales trends — all displayed through a clean Bootstrap-based dashboard UI.


---

 Tech Stack

Category	Technologies Used

Frontend	HTML5, CSS3, Bootstrap 5
Backend	Django (Python Framework)
Data Analysis	Pandas, Matplotlib, Seaborn
Database	SQLite (default Django DB)
Version Control	Git & GitHub



---

📊 Key Features

✅ Home Page (index.html)

Beautiful Bootstrap-based landing page with project overview and “View Dashboard” button.

Navigation bar and footer included.


✅ Dashboard Page (charts.html)

Displays visual insights generated dynamically from the dataset:

Sales by Region

Sales by Category

Monthly Sales Trend

Profit Distribution



✅ EDA Integration (eda_analysis.py)

Reads sales_data.csv dataset.

Cleans missing values, formats dates, removes duplicates.

Automatically generates chart PNGs using Matplotlib and Seaborn.


✅ Dynamic Chart Rendering

Charts are created on-the-fly when /charts/ page is accessed.

Static images are stored in dashboard/static/dashboard/charts/.


✅ Organized File Structure

analysis/ folder for data logic

templates/ folder for pages

static/ folder for assets

Django modular app design for clarity and scalability.



---

📂 Project Structure

RETAIL_DASHBOARD/
│
├── sale_project/               # Main project folder
│   └── urls.py                 # Project-level URL routing
│
├── dashboard/                  # Django App
│   ├── analysis/               # EDA logic
│   │   ├── data/
│   │   │   └── sales_data.csv  # Dataset file
│   │   └── eda_analysis.py     # EDA Python script
│   ├── static/                 # Static files (CSS, charts)
│   │   └── dashboard/
│   │       ├── css/style.css
│   │       └── charts/
│   ├── templates/              # HTML Templates
│   │   └── dashboard/
│   │       ├── index.html
│   │       └── charts.html
│   ├── urls.py
│   ├── views.py
│   └── models.py
│
├── db.sqlite3
└── manage.py


---

📈 Sample Dataset

Dataset used: Superstore Sales Dataset

You can also test using this mini sample file:

dashboard/analysis/data/sales_data.csv

(10 sample records for quick demo)


---

🧰 How to Run

1. Clone the repository

git clone https://github.com/<your-username>/retail-dashboard.git
cd retail-dashboard


2. Create & activate virtual environment

python -m venv venv
venv\Scripts\activate   # on Windows


3. Install dependencies

pip install -r requirements.txt


4. Run the server

python manage.py runserver


5. Open in browser
👉 http://127.0.0.1:8000/dashboard/


---

🧾 Future Enhancements

Add real-time data upload (CSV file upload feature).

Add interactive chart rendering using Plotly/Dash.

Add summary cards (Total Sales, Total Profit, etc.).

Integrate login & authentication for user-based dashboards.


---

... Developed By...

Neha Kamadi
🎓 MSc Computer Science
💡 Passionate about AI, Machine Learning, and Web Development
