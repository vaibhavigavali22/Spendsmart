# 💰 SpendSmart – Personal Expense Tracker

SpendSmart is a web-based personal expense tracking application developed using Python Flask and MySQL. It helps users record, manage, and monitor their daily expenses through a simple and user-friendly dashboard.

## ✨ Features

- **Dashboard:** View total expenses, monthly expenses, and transaction count.
- **Add Expenses:** Record expenses with title, amount, category, date, and description.
- **View Transactions:** Display all recorded expenses.
- **Edit Expenses:** Update existing expense records.
- **Delete Expenses:** Remove unwanted transactions.
- **Monthly Summary:** View monthly spending totals.
- **Category-wise Analysis:** Visualize spending patterns using a doughnut chart.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MySQL | Database management |
| HTML5 | Webpage structure |
| CSS3 | Styling |
| Bootstrap | Responsive user interface |
| JavaScript | Interactive functionality |
| Chart.js | Expense visualization |

## 📁 Project Structure

```text
SpendSmart/
│
├── app.py
├── db.py
├── test_db.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── add_expense.html
│   ├── transactions.html
│   ├── edit_expense.html
│   └── monthly_summary.html
│
└── static/
    └── css/
        └── style.css
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vaibhavigavali22/Spendsmart.git
```

### 2. Navigate to the project directory

```bash
cd Spendsmart
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Create a MySQL database named `spendsmart_db`.
- Create the required `expenses` table.
- Configure your database credentials using environment variables in a `.env` file.

Example:

```env
DB_PASSWORD=your_mysql_password
```

Keep your `.env` file private. Never upload it to GitHub.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🎯 Project Objective

The objective of SpendSmart is to provide a simple and effective platform for tracking personal expenses while demonstrating practical implementation of Python full-stack web development concepts.

## 👩‍💻 Developer

**Vaibhavi Ashok Gavali**

B.Tech – Computer Science and Engineering

---

*Developed as a Python Full Stack Development mini project.*