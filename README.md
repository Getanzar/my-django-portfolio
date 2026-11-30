# 🌐 Anzar Ul Haq – Python Developer Portfolio  

A clean and professional Django-powered portfolio showcasing my projects, skills, and certifications.  
This portfolio highlights my expertise in **Python, Django, REST APIs, and Full-Stack Web Development** with a focus on scalability and clean design.  

---

## ✨ Features  
- 🎨 **Dynamic Home Page** with profile image & hero background editable via Admin Panel.  
- 📝 **About Me & Journey** section with detailed intro.  
- 🛠 **Skills & Tools** section with icons for Python, Django, PostgreSQL, JavaScript, HTML, CSS, etc.  
- 💼 **Projects Showcase** with live links, GitHub repo links, and descriptions.  
- ⭐ **Client Reviews** and testimonials section.  
- 📜 **Certifications** including DICS Web Development and IBM Data Science (ongoing).  
- 📥 **Download CV** option.  
- 📩 **Contact Form** for easy communication.  

---

## ⚡ Tech Stack  
- **Backend:** Python, Django, Django REST Framework  
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript  
- **Database:** SQLite / PostgreSQL  
- **Data Science Tools:** Pandas, NumPy, Scikit-learn, TensorFlow (basics)  
- **Others:** Git, Docker, Render, Heroku, API Integrations  

---

## 🚀 Getting Started  

1. Clone the repository  
   ```bash
   git clone https://github.com/Getanzar/my-django-portfolio.git
   cd my-django-portfolio
   ```

2. Create and activate a virtual environment, then install dependencies from `requirements.txt`.
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Apply database migrations and create an admin account:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Start the site with `python manage.py runserver` and open `/admin/` to manage portfolio content.

## Managing projects and screenshots

In Django Admin, open **Projects** to edit an existing project or choose **Add project**. Fill in the title, short and full descriptions, technologies (space-separated), live URL, GitHub URL, and featured setting. The cover image is optional.

To add multiple page screenshots, use the **Project screenshots** inline rows at the bottom of the project form. Select an image for each row, add a caption such as “Home page” or “Product details”, set the order, and save the project. The project card uses the first gallery screenshot; the project detail page shows the full gallery.

To add a project later, choose **Add project**, enter its descriptions and links, add any screenshots in the inline gallery, then save. Project details and screenshots are managed in Admin; no template edits are needed.

## Inquiries, analytics, and launch settings

- **Services and freelance inquiry:** The homepage has a services overview and a dedicated project inquiry form. Submissions are saved as project leads.
- **Lead management:** In `/admin/`, use **Project inquiries** to search, filter, and update each lead's status. Existing contact messages remain available separately.
- **Recruiter and visitor analytics:** In **Site events**, review page views, Python/Data Analyst resume downloads, contact submissions, and project inquiries. The list summarizes the last 30 days and can be filtered by event and date. Tracking intentionally excludes visitor IPs, cookies, and full user-agent strings; the referrer is reduced to its hostname.
- **SEO and conversion tracking:** Set `SITE_URL` to the public HTTPS origin (for example, `https://example.com`) to enable canonical links and the sitemap. Set `GOOGLE_ANALYTICS_ID` to an optional GA4 measurement ID to send inquiry and contact lead events to Google Analytics. First-party event logging works without GA4.

The existing `build.sh` runs migrations during deployment. Configure `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS`, and `SITE_URL` in the hosting environment before launch. Set up and verify production email settings if you want contact-form notifications; the project inquiry workflow stores the request in admin.
