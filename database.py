import sqlite3
from pathlib import Path

DATABASE_FILE = Path(__file__).parent / 'scraped_data.db'

def create_database():
    """Create database and tables"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            url TEXT UNIQUE NOT NULL,
            author TEXT,
            publish_date TEXT,
            category TEXT,
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT,
            job_type TEXT,
            salary TEXT,
            description TEXT,
            url TEXT UNIQUE NOT NULL,
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def insert_article(title, description, url, author, publish_date, category):
    """Insert article into database"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO articles (title, description, url, author, publish_date, category)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (title, description, url, author, publish_date, category))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # URL already exists
        return False
    finally:
        conn.close()

def insert_job(title, company, location, job_type, salary, description, url):
    """Insert job into database"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO jobs (title, company, location, job_type, salary, description, url)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (title, company, location, job_type, salary, description, url))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_all_articles(limit=50):
    """Retrieve all articles from database"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM articles ORDER BY scraped_at DESC LIMIT ?', (limit,))
    articles = cursor.fetchall()
    conn.close()
    return articles

def get_articles_by_category(category, limit=50):
    """Get articles by category"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute(
        'SELECT * FROM articles WHERE category = ? ORDER BY scraped_at DESC LIMIT ?',
        (category, limit)
    )
    articles = cursor.fetchall()
    conn.close()
    return articles

def get_all_jobs(limit=50):
    """Retrieve all jobs from database"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM jobs ORDER BY scraped_at DESC LIMIT ?', (limit,))
    jobs = cursor.fetchall()
    conn.close()
    return jobs

def get_jobs_by_type(job_type, limit=50):
    """Get jobs by type"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute(
        'SELECT * FROM jobs WHERE job_type = ? ORDER BY scraped_at DESC LIMIT ?',
        (job_type, limit)
    )
    jobs = cursor.fetchall()
    conn.close()
    return jobs

def delete_old_data(days=30):
    """Delete data older than specified days"""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM articles 
        WHERE datetime(scraped_at) < datetime('now', '-' || ? || ' days')
    ''', (days,))
    cursor.execute('''
        DELETE FROM jobs 
        WHERE datetime(scraped_at) < datetime('now', '-' || ? || ' days')
    ''', (days,))
    conn.commit()
    conn.close()
