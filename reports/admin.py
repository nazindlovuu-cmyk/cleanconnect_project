from django.contrib import admin

from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = (
        'tracking_id',
        'issue_type',
        'status',
        'date_reported',
        'user',
    )
    list_filter = ('status', 'issue_type', 'date_reported')
    search_fields = ('tracking_id', 'location', 'description')
