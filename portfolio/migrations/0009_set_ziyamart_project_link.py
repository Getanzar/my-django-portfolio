from django.db import migrations


OLD_TITLE = "ecommerce website"
OLD_IMAGE = "project_images/PXL_20250821_012734414.LONG_EXPOSURE-01.COVER2.jpg"
NEW_TITLE = "ZiyaMart"
NEW_URL = "https://ziyamart.in/"


def set_ziyamart(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(title__iexact=OLD_TITLE).update(
        title=NEW_TITLE,
        live_url=NEW_URL,
        image="",
    )


def restore_ecommerce(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(title=NEW_TITLE, live_url=NEW_URL).update(
        title=OLD_TITLE,
        live_url="",
        image=OLD_IMAGE,
    )


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0008_project_screenshot_gallery"),
    ]

    operations = [
        migrations.RunPython(set_ziyamart, restore_ecommerce),
    ]
