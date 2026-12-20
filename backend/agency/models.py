from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models

class PublicPage(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=180)
    description = models.CharField(max_length=320, blank=True)
    body = models.TextField(blank=True, help_text='Plain text content shown on the public page.')
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return self.title

class NavigationItem(models.Model):
    label = models.CharField(max_length=80)
    url = models.CharField(max_length=200)
    position = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.label
    class Meta: ordering = ['position']

class Faq(models.Model):
    question = models.CharField(max_length=180)
    answer = models.TextField()
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.question
    class Meta: ordering = ['sort_order', 'id']

class ProcessStep(models.Model):
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=320)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.title
    class Meta: ordering = ['sort_order', 'id']

class Service(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=280)
    body = models.TextField(blank=True)
    icon = models.CharField(max_length=30, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    def __str__(self): return self.title
    class Meta: ordering = ['sort_order', 'title']

def validate_pdf(upload):
    if upload.size > 25 * 1024 * 1024:
        raise ValidationError('PDF files must be 25 MB or smaller.')
    if upload.read(5) != b'%PDF-':
        raise ValidationError('Upload a valid PDF document.')
    upload.seek(0)

class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=100, blank=True)
    summary = models.CharField(max_length=320, blank=True)
    body = models.TextField(blank=True)
    image = models.ImageField(upload_to='projects/', blank=True)
    document = models.FileField(upload_to='projects/documents/', blank=True, validators=[FileExtensionValidator(['pdf']), validate_pdf])
    external_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    def __str__(self): return self.title

class Article(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=320, blank=True)
    body = models.TextField(blank=True)
    image = models.ImageField(upload_to='articles/', blank=True)
    published_at = models.DateField(null=True, blank=True)
    is_published = models.BooleanField(default=False)
    def __str__(self): return self.title

class Offer(models.Model):
    title = models.CharField(max_length=160)
    body = models.CharField(max_length=320)
    link = models.CharField(max_length=240, blank=True)
    is_active = models.BooleanField(default=False)
    def __str__(self): return self.title

class SiteSettings(models.Model):
    brand_name = models.CharField(max_length=120, default='Creova Studio')
    contact_email = models.EmailField(default='studiocreova@gmail.com')
    contact_phone = models.CharField(max_length=30, blank=True)
    whatsapp_number = models.CharField(max_length=30, blank=True, validators=[RegexValidator(r'^\+?[0-9]{8,15}$', 'Use country code and digits only, e.g. 919876543210.')])
    instagram_url = models.URLField(default='https://www.instagram.com/creova.studio/')
    linkedin_url = models.URLField(default='https://www.linkedin.com/company/creova-studio/posts/?feedView=all')
    def __str__(self): return self.brand_name

class Lead(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    service = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)
    def __str__(self): return f'{self.name} — {self.created_at:%Y-%m-%d}'

class SourceDraft(models.Model):
    PATHS = [('frontend/src/main.tsx', 'Frontend app (TypeScript/React)'), ('frontend/src/styles.css', 'Global styles (CSS)'), ('frontend/index.html', 'HTML document')]
    path = models.CharField(max_length=120, choices=PATHS)
    code = models.TextField()
    note = models.CharField(max_length=240, blank=True)
    status = models.CharField(max_length=20, choices=[('draft', 'Draft'), ('reviewed', 'Reviewed'), ('released', 'Released')], default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.path} — {self.status}'
