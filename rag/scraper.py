import os
import requests
from bs4 import BeautifulSoup
import pdfplumber

def scrape_website(url):
    """
    Attempts to scrape text from a given educational URL.
    Uses headers to simulate a real browser and bypass basic scraping blocks.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Raise an error for bad status codes (4xx or 5xx)
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract text from paragraphs and headings
        paragraphs = soup.find_all(['p', 'h1', 'h2', 'h3'])
        text_content = "\n".join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
        
        if not text_content:
            print(f"Warning: No readable text found at {url}")
            return None
            
        print(f"Successfully scraped content from {url}")
        return text_content

    except Exception as e:
        print(f"Failed to scrape {url}. Error: {e}")
        return None


def extract_text_from_pdf(pdf_path):
    """
    Fallback method: Extracts text from a local PDF file.
    """
    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found at {pdf_path}")
        return None
        
    text_content = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_content += page_text + "\n"
                    
        print(f"Successfully extracted text from {pdf_path}")
        return text_content
    except Exception as e:
        print(f"Failed to read PDF. Error: {e}")
        return None


def get_educational_content(url=None, pdf_filename=None):
    """
    Main function to get content. Tries URL first, falls back to PDF if URL fails or isn't provided.
    """
    content = None
    
    # Try scraping the website first
    if url:
        print(f"Attempting to scrape {url}...")
        content = scrape_website(url)
        
    # Fallback to PDF if scraping failed or no URL was provided
    if not content and pdf_filename:
        print("Switching to PDF fallback...")
        # Assuming PDFs are stored in a 'data' folder at the root level
        pdf_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', pdf_filename)
        content = extract_text_from_pdf(pdf_path)
        
    return content

# Quick test
if __name__ == "__main__":
    # Test with a dummy Wikipedia link just to see if the web scraper works
    test_url = "https://ar.wikipedia.org/wiki/%D8%B0%D9%83%D8%A7%D8%A1_%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A"
    
    print("--- Testing Web Scraper ---")
    result = get_educational_content(url=test_url)
    if result:
        print(f"Scraped length: {len(result)} characters. Preview: \n{result[:200]}...")
