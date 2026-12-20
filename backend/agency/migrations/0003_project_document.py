from django.db import migrations, models
import agency.models
import django.core.validators


class Migration(migrations.Migration):
    dependencies = [('agency', '0002_navigationitem')]
    operations = [migrations.AddField(model_name='project', name='document', field=models.FileField(blank=True, upload_to='projects/documents/', validators=[django.core.validators.FileExtensionValidator(['pdf']), agency.models.validate_pdf]))]
