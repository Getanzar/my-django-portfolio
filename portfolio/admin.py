from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from django.db.models import Count

from .models import ContactMessage, Profile, Project, ProjectImage, ProjectInquiry, Review, SiteEvent


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ("image", "caption", "order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "live_url", "created_at")
    list_filter = ("featured", "created_at")
    search_fields = ("title", "short_description", "description", "technologies")
    inlines = (ProjectImageInline,)
    fieldsets = (
        ("Project details", {"fields": ("title", "short_description", "description", "technologies", "created_at", "featured")}),
        ("Links", {"fields": ("live_url", "github_url")}),
        ("Cover image", {"fields": ("image",)}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "title")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("author", "created_at")
    search_fields = ("author", "text")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    search_fields = ("name", "email", "message")


@admin.register(ProjectInquiry)
class ProjectInquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "service", "budget", "status", "created_at")
    list_filter = ("status", "service", "budget", "created_at")
    search_fields = ("name", "email", "details")
    list_editable = ("status",)
    readonly_fields = ("created_at",)
    fieldsets = (("Client", {"fields": ("name", "email")}), ("Project", {"fields": ("service", "budget", "timeline", "details")}), ("Follow-up", {"fields": ("status", "created_at")}))


@admin.register(SiteEvent)
class SiteEventAdmin(admin.ModelAdmin):
    change_list_template = "admin/portfolio/siteevent/change_list.html"
    list_display = ("event_type", "path", "resume_variant", "created_at")
    list_filter = ("event_type", "resume_variant", "created_at")
    search_fields = ("path", "source")
    readonly_fields = ("event_type", "path", "source", "resume_variant", "created_at")
    date_hierarchy = "created_at"

    def has_add_permission(self, request):
        return False

    def changelist_view(self, request, extra_context=None):
        recent = SiteEvent.objects.filter(created_at__gte=timezone.now() - timedelta(days=30))
        summary = {row["event_type"]: row["total"] for row in recent.values("event_type").annotate(total=Count("id"))}
        extra_context = extra_context or {}
        extra_context["analytics_30_days"] = {
            "page_view": summary.get("page_view", 0),
            "resume_download": summary.get("resume_download", 0),
            "contact_submit": summary.get("contact_submit", 0),
            "inquiry_submit": summary.get("inquiry_submit", 0),
        }
        return super().changelist_view(request, extra_context=extra_context)
