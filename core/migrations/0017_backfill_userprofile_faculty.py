from django.db import migrations


def backfill_non_professor_faculties(apps, schema_editor):
    UserProfile = apps.get_model("core", "UserProfile")

    profiles = UserProfile.objects.exclude(
        role="professor",
    ).filter(
        specialty__isnull=False,
    ).select_related("specialty")

    for profile in profiles.iterator():
        if profile.faculty_id != profile.specialty.faculty_id:
            profile.faculty_id = profile.specialty.faculty_id
            profile.save(update_fields=["faculty"])


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0016_userprofile_faculty"),
    ]

    operations = [
        migrations.RunPython(backfill_non_professor_faculties, migrations.RunPython.noop),
    ]
