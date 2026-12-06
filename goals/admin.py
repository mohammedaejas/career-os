from django.contrib import admin
from .models import Goal


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'target_date', 'status', 'created_at')
    list_filter = ('status', 'target_date')
    search_fields = ('title', 'user__username')