document.getElementById("scrapeBtn").addEventListener("click", async () => {
  const keyword = document.getElementById("keyword").value.trim();
  const resultsDiv = document.getElementById("results");
  resultsDiv.innerHTML = "";

  if (!keyword) {
    resultsDiv.innerHTML = "<p>Please enter a keyword</p>";
    return;
  }

  try {
    const response = await fetch(`http://localhost:5000/api/scrape?keyword=${encodeURIComponent(keyword)}`);
    const data = await response.json();

    if (!Array.isArray(data) || data.length === 0) {
      resultsDiv.innerHTML = "<p>No products found.</p>";
      return;
    }

    data.forEach(product => {
      const productDiv = document.createElement("div");
      productDiv.classList.add("product");

      productDiv.innerHTML = `
        <h3>${product.title}</h3>
        <p>Rating: ${product.rating || "N/A"}</p>
        <p>Reviews: ${product.reviews || "N/A"}</p>
        <img src="${product.image}" alt="${product.title}">
      `;

      resultsDiv.appendChild(productDiv);
    });
  } catch (error) {
    console.error("Error fetching data:", error);
    resultsDiv.innerHTML = "<p>Failed to fetch products.</p>";
  }
});
