from django.db import migrations


def seed(apps, schema_editor):
    Certificate = apps.get_model("main", "Certificate")
    for order, title in enumerate(["Python Essentials 1", "Python Essentials 2", "Programming in Java"], 1):
        Certificate.objects.create(order=order, title=title)


class Migration(migrations.Migration):
    dependencies = [("main", "0003_uploads_certificates")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
