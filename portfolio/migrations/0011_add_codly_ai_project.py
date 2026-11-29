from django.db import migrations


TITLE = "Codly AI — Local Coding Assistant"
SHORT_DESCRIPTION = "A Python desktop coding assistant powered by configurable Ollama models, with project-aware tools, reviewable edits, and approval-gated commands."
DESCRIPTION = """Codly is a Python desktop coding assistant that helps developers understand and improve existing codebases. It connects to a selected project folder and an Ollama chat model, then uses focused tools to list, search, and read source files, propose exact edits, and run supported development commands only after approval.

Why it is useful
Codly brings AI help into the project workspace instead of relying on copy-and-paste between a code editor and a separate chat. With a local Ollama model, project context stays on the developer's machine. File edits are shown as diffs before approval, commands require approval, sensitive files and directories are blocked, and original files are snapshotted so Codly's changes can be reviewed or rolled back.

Working across different devices
The model and Ollama endpoint are configurable. A lower-resource computer can use a smaller or quantized model and a smaller context window to reduce memory use, with a trade-off in capability and context. A machine with more memory or a capable GPU can run a larger coding model. A less powerful client can also use a reachable computer running an Ollama-compatible server, which moves inference to that host. The endpoint must support Ollama's chat and model-list APIs. Codly does not automatically detect hardware, provision cloud GPUs, or connect to arbitrary hosted model APIs.

The supplied screenshot shows the current setup: Qwen2.5-Coder 7B through a local Ollama endpoint. The interface is built with Python and Tkinter; Codly's agent integrates model calls with guarded project-file and development-command tools."""


def add_codly_project(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    defaults = {
        "short_description": SHORT_DESCRIPTION,
        "description": DESCRIPTION,
        "technologies": "Python Tkinter Ollama Local-LLM AI-Agent Code-Search Safe-Edits Git-Snapshot-Rollback",
        "github_url": "",
        "live_url": "",
        "featured": False,
        "image": "",
    }
    project, created = Project.objects.get_or_create(title=TITLE, defaults=defaults)
    if not created:
        Project.objects.filter(pk=project.pk).update(**defaults)


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0010_refresh_portfolio_case_studies"),
    ]

    operations = [
        migrations.RunPython(add_codly_project, migrations.RunPython.noop),
    ]
