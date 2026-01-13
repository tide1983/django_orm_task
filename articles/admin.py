from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope

class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()
        
        main_count = 0
        for form in self.forms:
            if not form.cleaned_data.get('DELETE', False):
                if form.cleaned_data.get('is_main', False):
                    main_count += 1
        
        if main_count == 0:
            raise ValidationError('Укажите основной раздел')
        elif main_count > 1:
            raise ValidationError('Основным может быть только один раздел')
        
        return self.cleaned_data

class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1
    verbose_name = 'Раздел статьи'
    verbose_name_plural = 'Разделы статьи'

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_at', 'display_tags']
    list_filter = ['published_at', 'tags']
    search_fields = ['title', 'text']
    inlines = [ScopeInline]
    fieldsets = (
        (None, {
            'fields': ('title', 'text', 'image')
        }),
        ('Дата публикации', {
            'fields': ('published_at',)
        }),
    )
    
    def display_tags(self, obj):
        tags = []
        for scope in obj.scopes.all():
            prefix = '*' if scope.is_main else ''
            tags.append(f"{prefix}{scope.tag.name}")
        return ", ".join(tags)
    display_tags.short_description = 'Разделы'