from django.test import TestCase, override_settings
from django.urls import reverse

from .models import ProjectInquiry, SiteEvent


class InquiryAndAnalyticsTests(TestCase):
    def test_home_records_page_view_without_ip(self):
        response = self.client.get(reverse("home"), REMOTE_ADDR="203.0.113.9")
        self.assertEqual(response.status_code, 200)
        event = SiteEvent.objects.get(event_type="page_view")
        self.assertEqual(event.path, "/")
        self.assertFalse(hasattr(event, "ip_address"))

    def test_valid_project_inquiry_is_saved_and_tracked(self):
        response = self.client.post(reverse("project_inquiry"), {
            "name": "Riya Client", "email": "riya@example.com", "service": "web_app",
            "budget": "500_1500", "timeline": "Next month", "details": "A small booking app.",
        })
        self.assertRedirects(response, "/?inquiry=sent#inquiry", fetch_redirect_response=False)
        self.assertEqual(ProjectInquiry.objects.count(), 1)
        self.assertTrue(SiteEvent.objects.filter(event_type="inquiry_submit").exists())

    def test_invalid_inquiry_is_not_saved(self):
        response = self.client.post(reverse("project_inquiry"), {"name": "", "email": "bad", "details": ""})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ProjectInquiry.objects.count(), 0)

    def test_contact_form_submission_is_tracked(self):
        response = self.client.post(reverse("home"), {
            "name": "Sam Visitor", "email": "sam@example.com", "message": "I'd like to connect.",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(SiteEvent.objects.filter(event_type="contact_submit").exists())
        self.assertContains(response, "Thanks for your message")

    def test_resume_download_records_variant(self):
        response = self.client.get(reverse("resume_download", args=["python"]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertTrue(SiteEvent.objects.filter(event_type="resume_download", resume_variant="python").exists())
        response.close()

    @override_settings(SITE_URL="https://portfolio.example")
    def test_sitemap_uses_configured_site_url(self):
        response = self.client.get(reverse("sitemap_xml"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "https://portfolio.example/")
