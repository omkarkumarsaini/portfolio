from django.db import migrations


def seed(apps, schema_editor):
    Project = apps.get_model("main", "Project")
    Skill = apps.get_model("main", "Skill")
    Project.objects.create(
        order=1, title="CampusOne AI – Smart University Digital Campus", tech="Python, Django",
        description="A campus ERP project bringing attendance, results, leave, feedback, notifications, library "
                    "and academic administration into one platform, with prototype demos of a campus FAQ assistant "
                    "and attendance support.")
    Project.objects.create(
        order=2, title="Job Search Platform", tech="Python, Django",
        description="A web platform for discovering jobs and applying to them.")
    for order, (category, items) in enumerate([
        ("Languages", "Python, Java, JavaScript (ES6+)"),
        ("Backend", "Django, REST API concepts, API integration"),
        ("Databases", "PostgreSQL, SQL"),
        ("Frontend", "HTML5, CSS3, React.js, Bootstrap, Tailwind CSS"),
        ("Tools", "Git, GitHub, VS Code, Postman"),
    ], 1):
        Skill.objects.create(order=order, category=category, items=items)


class Migration(migrations.Migration):
    dependencies = [("main", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
