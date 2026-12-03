
import requests
from bs4 import BeautifulSoup


def scrape_website(url):

    try:
        print("\nConnecting to website...")

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "PythonLearningScraper/1.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Website title
        print("\n===== WEBSITE TITLE =====")

        if soup.title:
            print(soup.title.get_text(strip=True))
        else:
            print("Title not found")

        # Headings
        print("\n===== HEADINGS =====")

        headings = soup.find_all(["h1", "h2", "h3"])

        if headings:
            for heading in headings:
                print(heading.get_text(" ", strip=True))
        else:
            print("No headings found")

        # Paragraphs
        print("\n===== PARAGRAPHS =====")

        paragraphs = soup.find_all("p")

        if paragraphs:
            for paragraph in paragraphs:
                print(paragraph.get_text(" ", strip=True))
        else:
            print("No paragraphs found")

        # Links
        print("\n===== LINKS =====")

        links = soup.find_all("a")

        if links:
            for link in links:
                text = link.get_text(" ", strip=True)
                href = link.get("href")

                if href:
                    print(text or "No link text", ":", href)
        else:
            print("No links found")

        print("\nScraping completed successfully!")

    except requests.exceptions.Timeout:
        print("Error: Website request timed out.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)


def main():

    print("===== WEBSITE INFORMATION SCRAPER =====")

    url = input("Enter website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        print("Please enter a valid URL starting with http:// or https://")
        return

    scrape_website(url)


if __name__ == "__main__":
    main()
