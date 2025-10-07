from django.contrib import admin
from .models import ImageText

@admin.register(ImageText)
class ImageTextAdmin(admin.ModelAdmin):
    # Fields shown in the admin list view
    list_display = ('id', 'created_at', 'short_text')

    # Fields that cannot be edited manually
    readonly_fields = ('created_at',)

    # Custom method to show only first 75 characters of extracted text
    def short_text(self, obj):
        if obj.extracted_text:
            return obj.extracted_text[:75] + ('...' if len(obj.extracted_text) > 75 else '')
        return ''
    short_text.short_description = 'Extracted Text (first 75 chars)'
