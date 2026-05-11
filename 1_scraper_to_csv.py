"""
1. Web Scraper to CSV
Scrape data from HTML tables or specific CSS selectors and save to CSV.

Usage:
    python scraper_to_csv.py <url> --selector "table" --output data.csv
    python scraper_to_csv.py <url> --css-selector ".pricing-table tr" --output prices.csv
"""

import argparse
import csv
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from html.parser import HTMLParser
import json


class SimpleHTMLParser(HTMLParser):
    """Extract text from HTML elements matching a selector pattern."""
    
    def __init__(self, selector_tag=None):
        super().__init__()
        self.selector_tag = selector_tag
        self.rows = []
        self.current_row = []
        self.in_target = False
        self.current_cell = ""
        self.depth = 0
    
    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'tr' and (not self.selector_tag or self.selector_tag == 'table'):
            self.in_target = True
            self.current_row = []
        elif self.in_target and tag.lower() in ['td', 'th']:
            self.current_cell = ""
            self.depth += 1
    
    def handle_data(self, data):
        if self.depth > 0:
            self.current_cell += data.strip()
    
    def handle_endtag(self, tag):
        if self.in_target and tag.lower() in ['td', 'th']:
            self.depth -= 1
            if self.depth <= 0:
                self.current_row.append(self.current_cell.strip())
                self.current_cell = ""
                self.depth = 0
        elif tag.lower() == 'tr' and self.in_target:
            if self.current_row:
                self.rows.append(self.current_row)


def fetch_html(url: str) -> str:
    """Fetch HTML content from URL."""
    req = Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; DataScraper/1.0)'})
    try:
        response = urlopen(req)
        return response.read().decode('utf-8', errors='replace')
    except HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}")
        sys.exit(1)
    except URLError as e:
        print(f"URL Error: {e.reason}")
        sys.exit(1)


def scrape_table(url: str, output_path: str = 'output.csv', selector: str = 'table') -> None:
    """Scrape HTML table and save to CSV."""
    html = fetch_html(url)
    parser = SimpleHTMLParser(selector)
    parser.feed(html)
    
    rows = parser.rows
    if not rows:
        print("No table data found. Try a different selector.")
        sys.exit(1)
    
    # Use first row as headers or generate them
    headers = rows[0]
    data_rows = rows[1:]
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data_rows)
    
    print(f"Scraped {len(data_rows)} rows to {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description='Scrape HTML tables to CSV')
    parser.add_argument('url', help='URL to scrape')
    parser.add_argument('-o', '--output', default='output.csv', help='Output CSV file')
    parser.add_argument('--selector', default='table', help='HTML tag to scrape (table, tr, div, etc.)')
    
    args = parser.parse_args()
    scrape_table(args.url, args.output, args.selector)


if __name__ == '__main__':
    main()
