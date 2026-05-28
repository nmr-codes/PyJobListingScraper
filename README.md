# 🐍 Python Job Listing Scraper

A powerful and efficient web scraper designed to extract job listings and save them for data analysis. It automatically captures the page source and structures the extracted job information into a clean CSV format. It will extract data from this web page: https://github.com/nmr-codes/PyJobListingScraper

---

## 🚀 Getting Started

### 1. Cloning the Repository
To run and use this project on your local machine, clone the repository and navigate into the project directory using your terminal:

```bash
git clone [https://github.com/nmr-codes/PyJobListingScraper](https://github.com/nmr-codes/PyJobListingScraper)
cd PyJobListingScraper
```

### 2. Installation & Running

Set up a virtual environment, install the required dependencies, and launch the scraper:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows:
.\.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python main.py

```

---

## 📊 Output Files

Once the execution is complete, the script will automatically generate **two** files in your root directory:

* 📂 `index.html` – Contains the raw HTML source code of the scraped page.
* 📄 `data.csv` – Contains the cleanly structured and parsed job listing data.

---

## 👤 Author

* **Abdurasul Nematxonov** - *Main Developer* - [nmr-codes](https://github.com/nmr-codes)
