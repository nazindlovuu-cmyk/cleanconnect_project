from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_default_resident(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Profile = apps.get_model('accounts', 'Profile')

    if User.objects.filter(username='resident').exists():
        return

    user = User(
        username='resident',
        email='resident@cleanconnect.local',
        first_name='Default',
        last_name='Resident',
        password=make_password('cleanconnect'),
    )
    user.save()
    Profile.objects.create(user=user, user_type='resident')


def remove_default_resident(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Profile = apps.get_model('accounts', 'Profile')
    user = User.objects.filter(username='resident').first()
    if user:
        Profile.objects.filter(user=user).delete()
        user.delete()


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_default_resident, remove_default_resident),
    ]
