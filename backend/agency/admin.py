from django.contrib import admin
from .models import Article, Faq, Lead, NavigationItem, Offer, ProcessStep, Project, PublicPage, Service, SiteSettings, SourceDraft
admin.site.site_header = 'Creova Studio — Site Admin'
admin.site.site_title = 'Creova Studio Admin'
admin.site.index_title = 'Manage website content'
@admin.register(PublicPage)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'updated_at')
    search_fields = ('title', 'slug', 'body')
    list_editable = ('is_published',)
@admin.register(NavigationItem)
class NavigationItemAdmin(admin.ModelAdmin):
    list_display = ('label', 'url', 'position', 'is_active')
    list_editable = ('position', 'is_active')
@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    list_display = ('question', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    search_fields = ('question', 'answer')
@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ('title', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'featured', 'is_published')
    list_editable = ('featured', 'is_published')
    search_fields = ('title', 'category', 'summary')
    prepopulated_fields = {'slug': ('title',)}
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('title', 'summary', 'body')
    prepopulated_fields = {'slug': ('title',)}
@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request): return not SiteSettings.objects.exists()
    def has_delete_permission(self, request, obj=None): return False
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'service', 'created_at', 'is_contacted')
    list_filter = ('is_contacted', 'service', 'created_at')
    list_editable = ('is_contacted',)
    readonly_fields = ('name', 'email', 'service', 'message', 'created_at')
    def has_add_permission(self, request): return False
@admin.register(SourceDraft)
class SourceDraftAdmin(admin.ModelAdmin):
    list_display = ('path', 'status', 'created_at')
    readonly_fields = ('created_at',)
