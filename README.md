# Web Scraping Pipeline: Unstructured to Structured Data

## 📖 Project Overview
This project demonstrates the ability to extract unstructured data from the web and transform it into a structured, queryable format. Using Python, this ETL pipeline scrapes a live Wikipedia article to extract HTML tables, cleans the data, and loads it into a local SQLite relational database.

This showcases a critical Data Engineering skill: acquiring data when formal APIs or clean CSV files are not available.

## 🧠 Key Concepts Demonstrated
* **Web Scraping:** Navigating and extracting specific HTML elements from a live webpage.
* **HTML Parsing:** Utilizing BeautifulSoup to parse messy web data.
* **Data Transformation:** Converting HTML tables into Pandas DataFrames and handling messy formatting/column alignment.
* **Database Loading:** Saving the structured DataFrame into an SQLite database for future analytical querying.

## 🛠️ Technologies Used
* **Python** (Core script)
* **BeautifulSoup4 & lxml** (HTML parsing and web scraping)
* **Requests** (HTTP requests and spoofing User-Agents)
* **Pandas** (Data manipulation and HTML table reading)
* **SQLite3** (Local relational database)

## 📁 Project Architecture
1. **`scrape_companies.py`:** The main ETL script. It sends an HTTP request to Wikipedia, parses the HTML DOM to find the target `wikitable`, extracts the text into a Pandas DataFrame, formats the columns, and loads the final dataset into `global_companies.db`.

## 🚀 How to Run
1. Ensure you have the required libraries installed (`pip install requests beautifulsoup4 pandas lxml html5lib`).
2. Run the scraper: `python scrape_companies.py`
3. The script will output a preview of the scraped data and generate the `global_companies.db` database in your local directory.