from flask import Flask, request, jsonify
from flask_cors import CORS
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Initialize Flask app
app = Flask(__name__)

# Enable CORS so frontend (different port) can access this backend
CORS(app)

@app.route("/api/scrape", methods=["GET"])
def scrape():
    """
    API endpoint to scrape Amazon search results based on a given keyword.
    Example: GET /api/scrape?keyword=laptop
    """
    keyword = request.args.get("keyword")
    if not keyword:
        return jsonify({"error": "Missing keyword parameter"}), 400

    # Configure Chrome browser to run headless (no visible window)
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")           # Run Chrome in headless mode
    chrome_options.add_argument("--no-sandbox")             # Required for some server environments
    chrome_options.add_argument("--disable-dev-shm-usage")  # Avoid shared memory issues in Docker
    chrome_options.add_argument("--window-size=1920,1080")  # Make sure content loads properly

    # Create a new Chrome WebDriver instance using webdriver_manager
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    try:
        # Build Amazon search URL with the keyword
        url = f"https://www.amazon.com/s?k={keyword}"

        # Open the page
        driver.get(url)

        # Wait for a couple of seconds to ensure content loads
        time.sleep(2)

        products = []

        # Select all search result items
        items = driver.find_elements(By.CSS_SELECTOR, "div.s-main-slot div.s-result-item")

        # Loop through each item and extract data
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

            # Only add to the list if there's a title and image
            if title and image:
                products.append({
                    "title": title,
                    "rating": rating,
                    "reviews": reviews,
                    "image": image
                })

        # Return the list of products as JSON
        return jsonify(products)

    except Exception as e:
        # If something goes wrong, send back the error message
        return jsonify({"error": str(e)}), 500

    finally:
        # Always close the browser after scraping
        driver.quit()

if __name__ == "__main__":
    # Start the Flask app on port 5000
    app.run(debug=True, port=5000)