from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('agency', '0003_project_document')]
    operations = [
        migrations.CreateModel(name='Faq', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('question', models.CharField(max_length=180)), ('answer', models.TextField()), ('sort_order', models.PositiveSmallIntegerField(default=0)), ('is_active', models.BooleanField(default=True))], options={'ordering': ['sort_order', 'id']}),
        migrations.CreateModel(name='ProcessStep', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=120)), ('description', models.CharField(max_length=320)), ('sort_order', models.PositiveSmallIntegerField(default=0)), ('is_active', models.BooleanField(default=True))], options={'ordering': ['sort_order', 'id']}),
    ]
