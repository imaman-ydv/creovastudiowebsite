from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('agency', '0001_initial')]
    operations = [migrations.CreateModel(name='NavigationItem', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('label', models.CharField(max_length=80)), ('url', models.CharField(max_length=200)), ('position', models.PositiveSmallIntegerField(default=0)), ('is_active', models.BooleanField(default=True))], options={'ordering': ['position']})]
