# --------------------------------------------
# Simple News Headline Scraper
# Author: Maheshwari
# Description: Fetches top news headlines from BBC News
# --------------------------------------------

import requests
from bs4 import BeautifulSoup
import csv

def get_news_headlines():
    # Website URL (you can change it if needed)
    url = "https://www.bbc.com/news"

    try:
        # Send HTTP GET request
        response = requests.get(url)
        response.raise_for_status()  # Check if request was successful

        # Parse HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all headline tags
        headlines = soup.find_all("h2")

        # Print headlines to console
        print("\n🗞️ Top BBC News Headlines:\n")
        for i, h in enumerate(headlines[:10], start=1):
            print(f"{i}. {h.get_text(strip=True)}")

        # Save headlines to a CSV file
        with open("headlines.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["S.No", "Headline"])
            for i, h in enumerate(headlines[:10], start=1):
                writer.writerow([i, h.get_text(strip=True)])

        print("\n✅ Headlines saved to 'headlines.csv'")

    except Exception as e:
        print("❌ Error:", e)


# Run the script
if __name__ == "__main__":
    get_news_headlines()
