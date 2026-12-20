from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0014_resource_author"),
    ]

    operations = [
        migrations.AddField(
            model_name="resource",
            name="document_date",
            field=models.DateField(default=django.utils.timezone.localdate),
        ),
    ]
