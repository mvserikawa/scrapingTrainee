# 🛒 Amazon Scraper (Flask + Selenium + Vite)

## 📌 Overview
This project is a **two-phase application** that scrapes Amazon search results and displays them on a simple webpage.

- **Backend**: Flask API that uses **Selenium** to scrape Amazon product data (title, rating, reviews, image).
- **Frontend**: HTML + CSS + Vanilla JavaScript built with **Vite**, allowing the user to search for products and view results.

---

## ⚙️ Features
- Search Amazon by keyword
- Extract:
  - Product Title
  - Rating (stars)
  - Number of Reviews
  - Product Image URL
- Display results in a clean, user-friendly interface
- Backend & frontend run separately during development

---

## 📂 Project Structure

project/
│
├── backend/ # Flask + Selenium scraper
│ ├── app.py # Main backend API file
│ └── requirements.txt # Backend dependencies
│
├── frontend/ # Vite frontend
│ ├── index.html
│ ├── style.css
│ └── main.js
│
└── README.md

yaml
Copiar
Editar

## 🖥️ Backend Setup (Flask + Selenium)

### 1. Create virtual environment & install dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows

pip install flask flask-cors selenium webdriver-manager

python app.py

http://localhost:5000

Frontend Setup (Vite + Vanilla JS)
1. Install dependencies
bash
Copiar
Editar
cd frontend
npm install
2. Run frontend
bash
Copiar
Editar
npm run dev
Frontend will be available at:

arduino
Copiar
Editar
http://localhost:5173
🔄 How It Works
The frontend provides a search box and a button.

When clicked, the frontend makes an AJAX request to the backend endpoint:

bash
Copiar
Editar
GET http://localhost:5000/api/scrape?keyword=your_search_term
The backend:

Launches a headless Chrome browser using Selenium

Navigates to Amazon search results for the given keyword

Extracts product data

Returns the data as JSON

The frontend displays the data in a styled list.

🛑 Notes & Limitations
Amazon actively blocks scraping, so:

Use delays between requests

Consider rotating User-Agents

Use proxies if doing large-scale scraping

The project is for educational purposes only.

HTML structure may change — selectors might need updating.
