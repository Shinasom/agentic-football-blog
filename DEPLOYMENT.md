# Deployment Guide

This guide covers deploying the Agentic Football Blog to production.

## Deployment Options

### Option 1: Render (Recommended)

Render provides free hosting for PostgreSQL and web services.

#### Prerequisites

- GitHub account with your repository
- Gemini API key

#### Steps

1. **Push Code to GitHub**
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push origin main
   ```

2. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub

3. **Create PostgreSQL Database**
   - Click "New +"
   - Select "PostgreSQL"
   - Name: `football-blog-db`
   - Plan: Free
   - Click "Create Database"
   - Copy the "Internal Database URL"

4. **Create Web Service**
   - Click "New +"
   - Select "Web Service"
   - Connect your GitHub repository
   - Configure:
     - Name: `football-blog`
     - Environment: `Python 3`
     - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate`
     - Start Command: `gunicorn football_blog.wsgi:application`

5. **Set Environment Variables**

   In the Render dashboard, add these environment variables:

   ```
   SECRET_KEY=<generate-random-string>
   DEBUG=False
   ALLOWED_HOSTS=<your-app-name>.onrender.com
   DATABASE_URL=<internal-database-url-from-step-3>
   GEMINI_API_KEY=<your-gemini-api-key>
   PYTHON_VERSION=3.11.0
   ```

6. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete

7. **Create Superuser**

   Use Render Shell:
   ```bash
   python manage.py createsuperuser
   ```

8. **Set Up Cron Job (Paid Plan Required)**

   For automated daily publishing, you need Render's paid plan with cron jobs.

   Alternatively, use:
   - **GitHub Actions** (see below)
   - **External cron service** like cron-job.org

### Option 2: Heroku

1. **Install Heroku CLI**
   ```bash
   brew install heroku/brew/heroku  # Mac
   ```

2. **Login and Create App**
   ```bash
   heroku login
   heroku create football-blog
   ```

3. **Add PostgreSQL**
   ```bash
   heroku addons:create heroku-postgresql:mini
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set SECRET_KEY=<random-string>
   heroku config:set DEBUG=False
   heroku config:set GEMINI_API_KEY=<your-key>
   heroku config:set ALLOWED_HOSTS=<your-app>.herokuapp.com
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

6. **Run Migrations**
   ```bash
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

7. **Set Up Scheduler**
   ```bash
   heroku addons:create scheduler:standard
   heroku addons:open scheduler
   ```

   Add job: `python manage.py publish_daily`

   Schedule: Daily at 22:00 UTC (adjust for IST)

### Option 3: DigitalOcean App Platform

1. **Create App**
   - Go to DigitalOcean App Platform
   - Connect GitHub repository

2. **Configure Database**
   - Add PostgreSQL database component

3. **Configure App**
   - Buildpack: Python
   - Build: `pip install -r requirements.txt`
   - Run: `gunicorn football_blog.wsgi:application`

4. **Add Environment Variables**
   - Same as Render setup

5. **Deploy**

## Automation Setup (GitHub Actions)

For free automated publishing, use GitHub Actions:

Create `.github/workflows/publish.yml`:

```yaml
name: Daily Article Publishing

on:
  schedule:
    - cron: '30 16 * * *'  # 10 PM IST (16:30 UTC)
  workflow_dispatch:  # Allow manual trigger

jobs:
  publish:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v2

      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt

      - name: Run publishing
        env:
          SECRET_KEY: ${{ secrets.SECRET_KEY }}
          DATABASE_URL: ${{ secrets.DATABASE_URL }}
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          DEBUG: False
        run: |
          python manage.py publish_daily
```

Add secrets in GitHub repository settings:
- `SECRET_KEY`
- `DATABASE_URL`
- `GEMINI_API_KEY`

## Post-Deployment Checklist

- [ ] Database migrations completed
- [ ] Superuser created
- [ ] Environment variables configured
- [ ] Static files collected
- [ ] SSL certificate enabled
- [ ] Custom domain configured (optional)
- [ ] Cron job/scheduler set up
- [ ] Test article generation
- [ ] Test article publishing
- [ ] Set up monitoring/alerts
- [ ] Configure backups

## Monitoring

### Logs

**Render:**
```bash
# View logs in dashboard or CLI
render logs -t <service-name>
```

**Heroku:**
```bash
heroku logs --tail
```

### Health Checks

Create a simple health check endpoint to monitor:
- Database connectivity
- API availability
- Last published article

### Error Alerts

Set up error notifications:
- Sentry integration
- Email alerts on failed generations
- Slack/Discord webhooks

## Scaling

As your blog grows:

1. **Upgrade database** to a paid plan
2. **Add caching** with Redis
3. **Use CDN** for static files
4. **Add rate limiting** for API calls
5. **Implement queue system** (Celery) for background tasks

## Security

- Keep `SECRET_KEY` secret
- Use environment variables for all sensitive data
- Enable HTTPS/SSL
- Set `DEBUG=False` in production
- Regularly update dependencies
- Use strong database passwords
- Limit admin access

## Backup Strategy

1. **Database Backups**
   - Enable automatic backups on hosting platform
   - Test restoration process

2. **Code Backups**
   - Use Git
   - Push to multiple remotes

3. **Content Backups**
   - Export posts regularly
   - Store generation logs

## Troubleshooting

### Deployment Fails

- Check build logs
- Verify all dependencies in requirements.txt
- Ensure Python version compatibility

### Database Connection Issues

- Verify DATABASE_URL is correct
- Check database is running
- Ensure IP whitelist (if applicable)

### Cron Job Not Running

- Verify time zone settings
- Check cron syntax
- Review execution logs
- Test command manually first

## Cost Estimation

**Free Tier:**
- Render: Free (with limitations)
- Heroku: Free dyno hours (deprecated, now paid)
- Database: Free tier available

**Paid (Recommended for Production):**
- Render: ~$7/month (web service) + $7/month (database)
- Heroku: ~$7/month (eco dyno) + $5/month (mini postgres)
- DigitalOcean: ~$12/month (basic app + database)

Plus:
- Domain name: ~$10-15/year (optional)
- Gemini API: Pay-as-you-go (low cost for this use case)
