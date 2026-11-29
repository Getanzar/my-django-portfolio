from django.db import models

class Review(models.Model):
    author = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review by {self.author}'

    class Meta:
        ordering = ['-created_at'] # Shows the newest reviews first

class Project(models.Model):
    title = models.CharField(max_length=200)

    short_description = models.CharField(
            max_length=255,
            default="",
            blank=True
        )

    description = models.TextField(
        help_text="Full description shown on project detail page."
    )

    image = models.ImageField(
        upload_to="project_images/",
        blank=True,
        help_text="Optional cover image. Add page screenshots below in the screenshot gallery.",
    )

    technologies = models.CharField(
        max_length=255,
        default="",
        blank=True
    )

    github_url = models.URLField(blank=True)

    live_url = models.URLField(blank=True)

    featured = models.BooleanField(default=False)

    created_at = models.DateField(blank=True, null=True)

    class Meta:
        ordering = ["-featured", "-id"]

    def __str__(self):
        return self.title

    @property
    def cover_image_url(self):
        """Return the first available gallery or cover image without broken links."""
        first_screenshot = next(iter(self.screenshots.all()), None)
        if first_screenshot and first_screenshot.image:
            return first_screenshot.image.url

        if self.image and self.image.storage.exists(self.image.name):
            return self.image.url

        return ""


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="screenshots",
    )
    image = models.ImageField(upload_to="project_images/gallery/")
    caption = models.CharField(max_length=160, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "project screenshot"
        verbose_name_plural = "project screenshots"

    def __str__(self):
        return self.caption or f"{self.project.title} screenshot"

class Profile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150)
    about = models.TextField()
    profile_image = models.ImageField(upload_to='profile_images/', default='default.jpg')
    cv = models.FileField(upload_to="cv/", blank=True, null=True)
    hero_background_image = models.ImageField(upload_to='hero/', blank=True, null=True)

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
