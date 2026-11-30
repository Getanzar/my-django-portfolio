from django.conf import settings


def site_settings(request):
    return {
        "SITE_URL": getattr(settings, "SITE_URL", ""),
        "GOOGLE_ANALYTICS_ID": getattr(settings, "GOOGLE_ANALYTICS_ID", ""),
    }
