# portfolio/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.http import FileResponse, HttpResponse
from django.contrib import messages
from django.contrib.staticfiles import finders
from .models import Profile, Project, Review, SiteEvent
from .forms import ContactForm, ProjectInquiryForm
from django.core.mail import send_mail
from django.conf import settings
from urllib.parse import urlsplit


def robots_txt(request):
    site_url = getattr(settings, "SITE_URL", "").rstrip("/")
    sitemap = f"Sitemap: {site_url}/sitemap.xml\n" if site_url else ""
    return HttpResponse(f"User-agent: *\nAllow: /\nDisallow: /admin/\n{sitemap}", content_type="text/plain")


def sitemap_xml(request):
    site_url = getattr(settings, "SITE_URL", "").rstrip("/")
    if not site_url:
        return HttpResponse("Set SITE_URL to enable the public sitemap.", status=404, content_type="text/plain")
    locations = [f"{site_url}/", *(f"{site_url}/project/{pk}/" for pk in Project.objects.values_list("pk", flat=True))]
    body = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n" + "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">" + "".join(f"<url><loc>{loc}</loc></url>" for loc in locations) + "</urlset>"
    return HttpResponse(body, content_type="application/xml")


def track_event(request, event_type, path="", resume_variant=""):
    """Store coarse first-party events; never collect IPs, cookies, or full user agents."""
    SiteEvent.objects.create(
        event_type=event_type,
        path=path[:300],
        source=urlsplit(request.META.get("HTTP_REFERER", "")).netloc[:255],
        resume_variant=resume_variant,
    )

def home(request):
    """
    Homepage view:
    - Fetches the user profile (with CV + profile image)
    - Fetches all projects
    - Fetches all reviews
    - Handles the contact form
    """
    profile = Profile.objects.first()
    projects = Project.objects.prefetch_related("screenshots")
    reviews = Review.objects.all()

    form = ContactForm()
    success = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()
            track_event(request, "contact_submit", request.path)

            # Optional: Send email notification
            send_mail(
                subject=f"New message from {message.name}",
                message=message.message,
                from_email=message.email,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=True,
            )

            success = True
            form = ContactForm()  # reset form after success

    # ✅ Added cv_url to context
    if request.method == "GET":
        track_event(request, "page_view", request.path)

    context = {
        'user': profile,
        'projects': projects,
        'reviews': reviews,
        'form': form,
        'success': success,
        "inquiry_form": ProjectInquiryForm(),
        "inquiry_success": request.GET.get("inquiry") == "sent",
    }
    return render(request, 'portfolio/home.html', context)


def project_detail(request, pk):
    """
    Project detail view
    """
    project = get_object_or_404(Project, pk=pk)
    if request.method == "GET":
        track_event(request, "page_view", request.path)
    return render(request, 'portfolio/project_detail.html', {'project': project})


def project_inquiry(request):
    if request.method != "POST":
        return redirect("home")
    form = ProjectInquiryForm(request.POST)
    if form.is_valid():
        form.save()
        track_event(request, "inquiry_submit", request.path)
        messages.success(request, "Thanks for the project details. I'll be in touch soon.")
        return redirect("/?inquiry=sent#inquiry")
    profile = Profile.objects.first()
    context = {
        "user": profile,
        "projects": Project.objects.prefetch_related("screenshots"),
        "reviews": Review.objects.all(),
        "form": ContactForm(),
        "inquiry_form": form,
        "inquiry_success": False,
    }
    return render(request, "portfolio/home.html", context, status=400)


def resume_download(request, variant):
    resumes = {
        "python": "resumes/Anzar_Ul_Haq_Python_Developer_Resume.pdf",
        "data": "resumes/Anzar_Ul_Haq_Data_Analyst_Resume.pdf",
    }
    relative_path = resumes.get(variant)
    file_path = finders.find(relative_path) if relative_path else None
    if not file_path:
        return redirect("home")
    track_event(request, "resume_download", request.path, variant)
    return FileResponse(open(file_path, "rb"), as_attachment=True, filename=relative_path.split("/")[-1], content_type="application/pdf")
