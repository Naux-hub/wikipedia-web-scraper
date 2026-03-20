import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
import io

def scrape_wikipedia():
    print("1. EXTRACT: Kopplar upp mot Wikipedia...")
    url = "https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue"
    
    # Vi lägger till "headers" för att låtsas att vi är en vanlig webbläsare
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    
    # Vi använder 'html.parser' som är inbyggt och superstabilt
    soup = BeautifulSoup(response.text, 'html.parser')

    print("2. TRANSFORM: Letar efter rätt tabell...")
    # Leta efter alla tabeller med klassen 'wikitable'
    tables = soup.find_all('table', {'class': 'wikitable'})
    
    if not tables:
        raise ValueError("Kunde inte hitta någon tabell på Wikipedia-sidan.")

    # Vi tar den allra första tabellen vi hittar
    target_table = tables[0]
    
    # Läs in HTML-tabellen till Pandas via en text-buffer
    table_html = io.StringIO(str(target_table))
    df_list = pd.read_html(table_html)
    df = df_list[0]

    # För att undvika problem med konstiga kolumnnamn plockar vi bara 
    # ut kolumn 1, 2, 3 och 5 (index 0, 1, 2, 4 i Python)
    df = df.iloc[:, [0, 1, 2, 4]] 
    
    # Vi döper om dem till egna, snygga namn
    df.columns = ['Name', 'Industry', 'Revenue', 'Headquarters']
    
    print("\n--- Förhandstitt på skrapad data ---")
    print(df.head())
    return df

def load_to_db(df):
    print("\n3. LOAD: Sparar företagslistan till databasen...")
    conn = sqlite3.connect("global_companies.db")
    df.to_sql("top_companies", conn, if_exists="replace", index=False)
    conn.close()
    print("✓ Klart! Datan är nu strukturerad och sparad i global_companies.db.")

# ==========================================
# HÄR KÖRS SJÄLVA PROGRAMMET
# ==========================================
try:
    data = scrape_wikipedia()
    load_to_db(data)
except Exception as e:
    print(f"\n❌ Ett fel uppstod: {e}")