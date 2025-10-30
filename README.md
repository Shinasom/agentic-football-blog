# ⚽ Agentic AI Football Blog

A fully autonomous, AI-powered football blog system built using Django.
This platform generates and publishes daily football articles — including match recaps, previews, and rest day commentary — entirely without human intervention.

## 🧠 Key Features

- **Intelligent Classification**: Automatically determines whether to write match recaps, previews, or rest day commentary
- **AI-Powered Content**: Generates high-quality articles using Google's Gemini API
- **Autonomous Publishing**: Publishes blogs daily at 10 PM IST without human intervention
- **Admin Dashboard**: Comprehensive admin panel for managing posts and monitoring generation logs
- **Flexible Architecture**: Modular, extensible codebase ready for customization
- **Production Ready**: Includes deployment configs for Render, Heroku, and other platforms

## 🛠 Tech Stack

- **Backend**: Python 3.11 + Django 4.2
- **AI**: Google Gemini API (gemini-pro model)
- **Database**: PostgreSQL
- **Automation**: Django management commands + Cron scheduling
- **Deployment**: Render / Heroku / DigitalOcean (configured)
- **Server**: Gunicorn + WhiteNoise

## 📁 Project Structure

```
football-blog/
├── blog/                          # Main Django app
│   ├── models.py                 # Post and GenerationLog models
│   ├── views.py                  # Blog views
│   ├── admin.py                  # Custom admin configuration
│   ├── services/                 # Business logic layer
│   │   ├── gemini_service.py    # Gemini API integration
│   │   ├── article_generator.py # Article generation logic
│   │   └── day_classifier.py    # Day type classification
│   └── management/commands/      # Django commands
│       ├── generate_article.py  # Manual article generation
│       └── publish_daily.py     # Automated daily workflow
├── football_blog/                # Django project settings
├── templates/                    # HTML templates
│   ├── base.html
│   └── blog/
│       ├── home.html
│       ├── post_list.html
│       └── post_detail.html
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variables template
├── render.yaml                   # Render deployment config
├── Procfile                      # Heroku deployment config
├── SETUP.md                      # Setup instructions
└── DEPLOYMENT.md                 # Deployment guide
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 12+
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd agentic-football-blog
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up database**
   ```bash
   createdb football_blog
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Start server**
   ```bash
   python manage.py runserver
   ```

Visit http://localhost:8000 for the blog and http://localhost:8000/admin for the admin panel.

## 📝 Usage

### Generate an Article (Draft)

```bash
python manage.py generate_article
```

### Generate and Publish Immediately

```bash
python manage.py generate_article --publish
```

### Run Daily Publishing Workflow

```bash
python manage.py publish_daily
```

### Set Up Automation (Cron)

Add to crontab for daily publishing at 10 PM IST:

```bash
0 22 * * * cd /path/to/football-blog && /path/to/venv/bin/python manage.py publish_daily
```

## 📚 Documentation

- [Setup Guide](SETUP.md) - Detailed local setup instructions
- [Deployment Guide](DEPLOYMENT.md) - Production deployment instructions

## 🎯 How It Works

1. **Classification**: The `DayClassifier` determines what type of article to write based on the current day
2. **Generation**: The `ArticleGenerator` creates a tailored prompt and sends it to Gemini API
3. **Creation**: A `Post` object is created with the generated content
4. **Publishing**: The post is marked as published and becomes visible on the blog
5. **Logging**: All generation attempts are logged in `GenerationLog` for monitoring

## 🔧 Customization

### Modify Article Types

Edit `blog/services/day_classifier.py` to customize when different article types are generated.

### Integrate Real Match Data

Replace the sample data in `DayClassifier` with API calls to:
- Football-Data.org API
- API-Football
- SportsData.io
- Or any other sports data provider

### Customize Prompts

Edit `blog/services/article_generator.py` to modify AI prompts and article style.

### Styling

Customize templates in `templates/blog/` to match your brand.

## 🚀 Deployment

The project includes configuration for multiple platforms:

- **Render**: See `render.yaml`
- **Heroku**: See `Procfile`
- **Others**: Easily adaptable

Refer to [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 📊 Admin Features

The Django admin panel includes:

- Post management with publish/unpublish actions
- Generation log monitoring
- Custom status badges
- Filtering and search capabilities
- Bulk operations

## 🔐 Security

- Environment-based configuration
- Secret key management
- PostgreSQL with proper credentials
- Production-ready settings
- HTTPS-ready

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available under the MIT License.

## 🎓 Learning Resources

This project demonstrates:

- Django best practices
- AI/LLM integration
- Task automation
- Service-oriented architecture
- Production deployment

## 📞 Support

For issues or questions:

1. Check the documentation (SETUP.md, DEPLOYMENT.md)
2. Review existing issues
3. Open a new issue with details

## 🔗 Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Google Gemini API](https://ai.google.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## 🙏 Acknowledgments

Built with:
- Django web framework
- Google Gemini AI
- PostgreSQL database
- Open source community

---

**Note**: This is an autonomous system. Once deployed with proper scheduling, it will generate and publish articles without human intervention. Monitor the admin panel and logs to ensure smooth operation.
