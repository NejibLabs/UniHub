from django.db import migrations, models


def copy_subject_specialties(apps, schema_editor):
    Subject = apps.get_model("core", "Subject")
    through = Subject.specialties.through
    for subject in Subject.objects.exclude(specialty_id=None).iterator():
        through.objects.get_or_create(subject_id=subject.pk, specialty_id=subject.specialty_id)


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0017_backfill_userprofile_faculty"),
    ]

    operations = [
        migrations.AddField(
            model_name="subject",
            name="specialties",
            field=models.ManyToManyField(blank=True, related_name="subjects", to="core.specialty"),
        ),
        migrations.RunPython(copy_subject_specialties, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="subject",
            name="specialty",
        ),
    ]
