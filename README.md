# Web Scraper with Database

A production-ready web scraper that collects data from websites and stores it in SQLite. Perfect for building data pipelines, monitoring, and research projects.

## Features

- 🌐 **Multi-Source Scraping** - Scrape from multiple websites
- 💾 **SQLite Database** - Persistent data storage with SQL queries
- 📅 **Scheduled Tasks** - Automatic scraping on a schedule
- 🔄 **Data Management** - Insert, query, and cleanup old data
- 🛡️ **Respectful Scraping** - Rate limiting and proper headers
- 📊 **Easy Querying** - Access scraped data with simple functions
- 🚀 **Production Ready** - Logging, error handling, and best practices

## Tech Stack

- **Scraping**: BeautifulSoup4, Requests
- **Database**: SQLite3
- **Scheduling**: Schedule library
- **Data**: Pandas for analysis

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/adityashm/web-scraper-project.git
   cd web-scraper-project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Scrape

```bash
python scraper.py
```

### Schedule Automatic Scraping

```bash
python scheduler.py
```

### Query Data

```python
from database import get_all_articles, get_articles_by_category, get_all_jobs

# Get all articles
articles = get_all_articles(limit=50)
for article in articles:
    print(article)

# Get articles by category
tech_articles = get_articles_by_category('Technology')

# Get all jobs
jobs = get_all_jobs(limit=50)
```

## Database Schema

### Articles Table
```sql
CREATE TABLE articles (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    url TEXT UNIQUE,
    author TEXT,
    publish_date TEXT,
    category TEXT,
    scraped_at TIMESTAMP
);
```

### Jobs Table
```sql
CREATE TABLE jobs (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    location TEXT,
    job_type TEXT,
    salary TEXT,
    description TEXT,
    url TEXT UNIQUE,
    scraped_at TIMESTAMP
);
```

## Project Structure

```
web-scraper-project/
├── scraper.py         # Main scraper class
├── database.py        # Database operations
├── scheduler.py       # Task scheduling
├── requirements.txt   # Dependencies
└── README.md         # Documentation
```

## Configuration

Edit `scraper.py` to add your own scraping targets:

```python
def scrape_custom_source(self):
    url = "https://your-website.com"
    response = requests.get(url, headers=self.headers)
    soup = BeautifulSoup(response.content, 'html.parser')
    # Extract data and insert into database
```

## Scheduling Examples

Run scraper every 6 hours:
```python
schedule.every(6).hours.do(scheduled_scrape)
```

Run scraper every Monday:
```python
schedule.every().monday.at("10:30").do(scheduled_scrape)
```

## Best Practices

- ✅ Always include `User-Agent` header
- ✅ Add delays between requests
- ✅ Respect `robots.txt` and terms of service
- ✅ Handle errors gracefully
- ✅ Log all activity
- ✅ Clean up old data regularly

## Deployment

### Run as Background Service

```bash
# Using supervisor (Linux)
[program:scraper]
command=/path/to/venv/bin/python /path/to/scheduler.py
autostart=true
autorestart=true
```

### Docker Deployment

```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "scheduler.py"]
```

## License

MIT License

## Author

Aditya Sharma
- GitHub: https://github.com/adityashm
- Portfolio: https://adityashm.me
