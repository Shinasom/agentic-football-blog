# Setup Guide

This guide will help you set up the Agentic Football Blog on your local machine or server.

## Prerequisites

- Python 3.11+
- PostgreSQL 12+
- Google Gemini API key

## Local Development Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd agentic-football-blog
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up PostgreSQL Database

```bash
# Create database
createdb football_blog

# Or using psql
psql -U postgres
CREATE DATABASE football_blog;
\q
```

### 5. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=football_blog
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

GEMINI_API_KEY=your-gemini-api-key
```

### 6. Run Migrations

```bash
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Visit http://localhost:8000 to see the blog.
Visit http://localhost:8000/admin to access the admin panel.

## Testing Article Generation

### Generate an Article (Draft)

```bash
python manage.py generate_article
```

### Generate and Publish Immediately

```bash
python manage.py generate_article --publish
```

### Run Full Daily Publishing Workflow

```bash
python manage.py publish_daily
```

## Setting Up Automation

### Using Cron (Linux/Mac)

1. Open crontab:
```bash
crontab -e
```

2. Add the following line (adjust paths):
```bash
0 22 * * * cd /path/to/football-blog && /path/to/venv/bin/python manage.py publish_daily >> /var/log/football-blog/cron.log 2>&1
```

3. Create log directory:
```bash
mkdir -p /var/log/football-blog
```

### Using Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger to Daily at 22:00
4. Action: Start a program
5. Program: `C:\path\to\venv\Scripts\python.exe`
6. Arguments: `manage.py publish_daily`
7. Start in: `C:\path\to\football-blog`

## Deployment

See `DEPLOYMENT.md` for deployment instructions.

## Troubleshooting

### Database Connection Error

- Verify PostgreSQL is running: `pg_isready`
- Check credentials in `.env`
- Ensure database exists

### Gemini API Error

- Verify API key is correct
- Check API quota/limits
- Ensure `google-generativeai` is installed

### Article Not Publishing

- Check logs: `tail -f blog.log`
- Verify cron job is running: `crontab -l`
- Check Django timezone settings

## Project Structure

```
football-blog/
├── blog/                    # Main blog app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── admin.py            # Admin configuration
│   ├── services/           # Business logic
│   │   ├── gemini_service.py
│   │   ├── article_generator.py
│   │   └── day_classifier.py
│   └── management/
│       └── commands/       # Django commands
├── football_blog/          # Project settings
│   ├── settings.py
│   └── urls.py
├── templates/              # HTML templates
├── manage.py
└── requirements.txt
```

## Next Steps

1. Customize the day classifier in `blog/services/day_classifier.py`
2. Integrate with real match data APIs
3. Customize article prompts in `blog/services/article_generator.py`
4. Style the templates to match your brand
5. Set up monitoring and error alerts
