from django.db import migrations


ZIYAMART_DESCRIPTION = """ZIYAMART is a live multi-category commerce and local-delivery platform I built from an initial idea into a working business model. Its customer experience brings shopping, food, and groceries together, while its operations tools support the work behind each order.

What I built
- Django storefront with product discovery, cart, checkout, and customer accounts
- Razorpay payment integration and order tracking
- Shop, food, and grocery experiences for customers
- PostgreSQL data layer and a REST API designed for mobile app integration
- Operations dashboard for sellers, delivery agents, customers, catalog, inventory, local deliveries, orders, and payouts

The screenshots show the customer storefront and the operations dashboard. Visit the live product at ziyamart.in."""

STOCK_DESCRIPTION = """A Streamlit stock analysis and prediction app that retrieves five years of market history from Yahoo Finance, calculates 100-day and 200-day moving averages, and trains a Linear Regression model to estimate the next trading day's closing price. It visualizes historical prices, moving averages, and the model estimate.

The project demonstrates data retrieval, feature engineering, exploratory visualization, and a simple machine-learning workflow. Predictions are model estimates, not financial advice."""

PORTFOLIO_DESCRIPTION = """A personal portfolio built with Django and deployed on Render to present project case studies, credentials, and direct recruiter contact options.

Implementation
- Responsive interface using HTML, CSS, Bootstrap, and JavaScript
- Django project and case-study pages managed through the admin
- WhiteNoise static-file serving with Django collectstatic and hashed manifest assets
- Database connection configured through DATABASE_URL, with SQLite fallback
- Separate downloadable Python Developer and Data Analyst resumes

The portfolio links to live projects, source repositories, and the verified IBM credential."""


def refresh_case_studies(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")

    ziya = Project.objects.filter(title__iexact="ZiyaMart").first()
    if ziya:
        Project.objects.filter(pk=ziya.pk).update(
            title="ZIYAMART — E-commerce Marketplace",
            short_description="Built from idea to live product: a multi-category marketplace combining shopping, food, groceries, checkout, payments, and local-delivery operations.",
            description=ZIYAMART_DESCRIPTION,
            technologies="Django Python PostgreSQL REST-API Razorpay Bootstrap JavaScript",
            github_url="https://github.com/Getanzar/ecommerce-website-with-razorpay-integration",
            live_url="https://ziyamart.in/",
            featured=True,
            image="",
        )

    stock = Project.objects.filter(title__iexact="stock predictor app").first()
    if stock:
        Project.objects.filter(pk=stock.pk).update(
            title="Stock Price Prediction & Analysis",
            short_description="A Streamlit analysis app combining historical market data, moving-average features, visualizations, and a linear-regression estimate.",
            description=STOCK_DESCRIPTION,
            technologies="Python Streamlit Yahoo-Finance Pandas NumPy Scikit-learn Matplotlib",
            github_url="https://github.com/Getanzar/stock-predictor1",
            featured=False,
        )

    portfolio = Project.objects.filter(title__iexact="portfolio").first()
    if portfolio:
        Project.objects.filter(pk=portfolio.pk).update(
            title="Personal Developer Portfolio",
            short_description="A Django portfolio deployed on Render, with project case studies, a verified credential, and recruiter-ready resume downloads.",
            description=PORTFOLIO_DESCRIPTION,
            technologies="Django Python Bootstrap JavaScript Render WhiteNoise",
            github_url="https://github.com/Getanzar/my-django-portfolio",
            live_url="https://anzar-portfolio.onrender.com/",
            featured=False,
        )


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0009_set_ziyamart_project_link"),
    ]

    operations = [
        migrations.RunPython(refresh_case_studies, migrations.RunPython.noop),
    ]
