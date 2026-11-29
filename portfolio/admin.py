from django.contrib import admin

from .models import ContactMessage, Profile, Project, ProjectImage, Review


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
