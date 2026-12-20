import os
from django.core.asgi import get_asgi_application
from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from starlette.applications import Starlette
from starlette.routing import Mount
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django_app = get_asgi_application()
api = FastAPI(title='Creova Studio API')
class ContactSubmission(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    service: str = Field(default='', max_length=100)
    message: str = Field(min_length=1, max_length=5000)
@api.get('/health')
def health():
    return {'status': 'ok'}
@api.get('/content')
def content():
    from agency.models import Article, Faq, NavigationItem, ProcessStep, Service, Project, PublicPage, Offer, SiteSettings
    settings = SiteSettings.objects.first()
    return {'services': list(Service.objects.filter(is_published=True).values('title', 'slug', 'summary', 'body', 'icon')), 'projects': list(Project.objects.filter(is_published=True).values('title', 'slug', 'category', 'summary', 'body', 'image', 'document', 'external_url', 'featured')), 'pages': list(PublicPage.objects.filter(is_published=True).values('slug', 'title', 'description', 'body')), 'navigation': list(NavigationItem.objects.filter(is_active=True).values('label', 'url')), 'process_steps': list(ProcessStep.objects.filter(is_active=True).values('title', 'description')), 'faqs': list(Faq.objects.filter(is_active=True).values('question', 'answer')), 'articles': list(Article.objects.filter(is_published=True).values('title', 'slug', 'summary', 'body', 'image', 'published_at')), 'offers': list(Offer.objects.filter(is_active=True).values('title', 'body', 'link')), 'settings': {'brand_name': settings.brand_name, 'contact_email': settings.contact_email, 'contact_phone': settings.contact_phone, 'whatsapp_number': settings.whatsapp_number, 'instagram_url': settings.instagram_url, 'linkedin_url': settings.linkedin_url} if settings else {}}
@api.get('/sitemap.xml')
def sitemap():
    from agency.models import Article, Project, PublicPage, Service
    base = 'https://creovastudio.in'
    paths = ['/', '/services', '/work']
    paths.extend(f'/{page.slug}' for page in PublicPage.objects.filter(is_published=True).exclude(slug='home').only('slug'))
    paths.extend(f'/services/{service.slug}' for service in Service.objects.filter(is_published=True).only('slug'))
    paths.extend(f'/work/{project.slug}' for project in Project.objects.filter(is_published=True).only('slug'))
    paths.extend(f'/insights/{article.slug}' for article in Article.objects.filter(is_published=True).only('slug'))
    urls = ''.join(f'<url><loc>{base}{path}</loc></url>' for path in dict.fromkeys(paths))
    return Response(content=f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', media_type='application/xml')
@api.post('/contact')
def contact(form: ContactSubmission):
    from agency.models import Lead
    lead = Lead.objects.create(name=form.name.strip(), email=form.email, service=form.service[:100], message=form.message.strip())
    return {'received': True, 'reference': lead.pk}
application = Starlette(routes=[Mount('/api', app=api), Mount('/', app=django_app)])
