from flask import Flask, request, jsonify
from flask_cors import CORS
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

app = Flask(__name__)
CORS(app)

@app.route("/api/scrape", methods=["GET"])
def scrape():
    keyword = request.args.get("keyword")
    if not keyword:
        return jsonify({"error": "Missing keyword parameter"}), 400

    # Selenium headless Chrome setup
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    try:
        url = f"https://www.amazon.com/s?k={keyword}"
        driver.get(url)
        time.sleep(2)  # Let the page load — adjust if needed

        products = []
        items = driver.find_elements(By.CSS_SELECTOR, "div.s-main-slot div.s-result-item")

        for item in items:
            try:
                title_elem = item.find_element(By.CSS_SELECTOR, "h2 a span")
                title = title_elem.text.strip()
            except:
                title = None

            try:
                rating_elem = item.find_element(By.CSS_SELECTOR, "span.a-icon-alt")
                rating = rating_elem.text.strip()
            except:
                rating = None

            try:
                reviews_elem = item.find_element(By.CSS_SELECTOR, "span.a-size-base")
                reviews = reviews_elem.text.strip()
            except:
                reviews = None

            try:
                image_elem = item.find_element(By.CSS_SELECTOR, "img.s-image")
                image = image_elem.get_attribute("src")
            except:
                image = None

            if title and image:
                products.append({
                    "title": title,
                    "rating": rating,
                    "reviews": reviews,
                    "image": image
                })

        return jsonify(products)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        driver.quit()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
