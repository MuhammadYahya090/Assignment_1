## Job Scraping Data Engineering Pipeline
## Project Overview
This project is a multi-stage data engineering pipeline designed to collect and analyze job market data. It uses a hybrid approach:

Selenium: Handles dynamic content and navigation to collect job detail URLs.

Scrapy: Performant, concurrent scraping of individual job descriptions and metadata.

Pandas: Data cleaning and analytical reporting.

## Tech Stack
Language: Python 3.10+

Automation: Selenium 4.x & WebDriver Manager

Framework: Scrapy

Data Analysis: Pandas

Version Control: Git (Feature-branch workflow)


## Setup & Installation
Clone the repository:
git clone <your-repo-url>
cd job_scraper_project

Create and activate a virtual environment:
python -m venv venv

Windows: venv\Scripts\activate | Mac: source venv/bin/activate
Install dependencies:
pip install selenium scrapy pandas webdriver-manager

## Pipeline Execution Steps
## Step 1: Link Extraction (Selenium)
Run this script to open the browser, filter for roles (Data/Software), and save URLs.
Command: python selenium/link_scraper.py
Output: data/raw/job_links.csv

## Step 2: Data Scraping (Scrapy)
Navigate to the scrapy folder and run the spider to visit all collected links.
Command:
cd scrapy_project
scrapy crawl job_spider -o ../data/final/jobs.csv
Output: data/final/jobs.csv

## Step 3: Analysis (Pandas)
Run the analysis script to generate the final report on top skills and hiring trends.
Command: python analysis/data_analysis.py

## Best Practices Implemented
Headless Browser: Selenium configured for efficiency.

Throttling: Scrapy settings include download delays to respect site robots.txt.

Modularity: Separation of concerns between link discovery and data extraction.