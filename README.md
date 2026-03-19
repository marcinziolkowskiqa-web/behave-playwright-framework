# 🚀 Behave + Playwright Test Automation Framework

## 📌 Overview

This project is a test automation framework built using:

* **Behave (BDD)**
* **Playwright (browser automation)**
* **Python**

It demonstrates automated UI testing of a login functionality using real test application.

---

## 🧪 Test Scenario

The framework automates login flow on:
👉 https://the-internet.herokuapp.com/login

### ✔️ Covered cases:

* Successful login
* (optional) Failed login

---

## 🏗️ Project Structure

```
project/
│
├── features/
│   ├── login.feature
│   ├── environment.py
│   └── steps/
│       └── login_steps.py
│
├── pages/
│   └── login_page.py
│
├── reports/
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

```bash
pip install -r requirements.txt
python -m playwright install
```

---

## ▶️ Run tests

```bash
python -m behave
```

---

## 📊 Run with Allure report

```bash
python -m behave -f allure_behave.formatter:AllureFormatter -o reports/
allure serve reports/
```

---

## 🧠 Key Concepts

* BDD (Behavior Driven Development)
* Page Object Model (POM)
* Playwright auto-waiting
* Test reporting (Allure)

---

## 💼 Author

Automation QA Engineer (Python + Playwright + BDD)
