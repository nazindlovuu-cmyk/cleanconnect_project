from django.contrib.auth.hashers import make_password
from django.db import migrations
from django.utils import timezone


def seed_demo_reports(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Report = apps.get_model('reports', 'Report')

    user, created = User.objects.get_or_create(
        username='demo_resident',
        defaults={
            'email': 'demo@cleanconnect.local',
            'first_name': 'Demo',
            'last_name': 'Resident',
            'password': make_password(None),
        },
    )
    if not user.password:
        User.objects.filter(pk=user.pk).update(password=make_password(None))

    if Report.objects.filter(tracking_id__in=('WC-DEMO01', 'WC-DEMO02')).exists():
        return

    now = timezone.now()
    Report.objects.create(
        user=user,
        tracking_id='WC-DEMO01',
        issue_type='Missed Collection',
        description=(
            'Household waste was not collected on the scheduled day (Tuesday). '
            'Bins were left at the kerb from 06:00.'
        ),
        location='Extension 5, near corner of Maseko Street',
        status='In Progress',
        date_reported=now,
    )
    Report.objects.create(
        user=user,
        tracking_id='WC-DEMO02',
        issue_type='Illegal Dumping',
        description=(
            'Mixed building rubble and black bags dumped beside the storm drain. '
            'Present for several days.'
        ),
        location='Open plot opposite community hall',
        status='Submitted',
        date_reported=now,
    )


def remove_demo_reports(apps, schema_editor):
    Report = apps.get_model('reports', 'Report')
    User = apps.get_model('auth', 'User')
    Report.objects.filter(tracking_id__in=('WC-DEMO01', 'WC-DEMO02')).delete()
    User.objects.filter(username='demo_resident').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('reports', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_demo_reports, remove_demo_reports),
    ]
