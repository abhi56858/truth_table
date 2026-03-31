# Boolean Logic Modeler & Truth Table Generator

A lightweight, web-based tool built with Python and Flask that dynamically generates truth tables for custom Boolean logic expressions.

## 🚀 Features

* **Dynamic Evaluation:** Automatically parses custom Boolean expressions and extracts unique variables (e.g., `A`, `B`, `C`).
* **Standard Operators:** Fully supports the foundational logic operators: **`AND`**, **`OR`**, **`NOT`**, as well as parentheses `()` for complex grouping.
* **Instant Truth Tables:** Calculates and displays all possible $2^n$ binary combinations (1s and 0s) for the provided variables and outputs the final logical result.
* **Clean UI:** Features a minimalist, responsive frontend designed with pure HTML/CSS and rendered via Jinja2 templates.
* **Error Handling:** Gracefully catches invalid syntax and provides clear feedback to the user without breaking the application.

## 🛠️ Tech Stack

* **Backend:** Python 3, Flask, `itertools`, `re` (Regular Expressions)
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **Logic Evaluation:** Python's native `eval()` mapped safely to boolean operators.

## 📦 Installation & Setup

Follow these steps to run the application locally on your machine.

## 📂 Project Structure
- ├── app.py                  # Main Flask application and logic parser
- ├── templates/
- │   └── index.html          # Frontend UI and Jinja2 templating
- └── README.md               # Project documentation

**1. Clone the repository**
```bash
git clone [https://github.com/yourusername/boolean-logic-modeler.git](https://github.com/yourusername/boolean-logic-modeler.git)
cd boolean-logic-modeler


