from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import EventReport
from .models import EventBudget, BudgetItem
from .models import EventAttendance, Attendee




@admin.register(EventReport)
class EventReportAdmin(admin.ModelAdmin):
    list_display = ("event_title", "event_date")  # Show these fields in the admin panel
    search_fields = ("event_title", "event_report")  # Add search functionality
    list_filter = ("event_date",)  # Allow filtering by date
    ordering = ("-event_date",)  # Sort by latest event date first
    readonly_fields = ('event_date',)  # Prevent editing the date


class BudgetItemInline(admin.TabularInline):
    model = BudgetItem
    extra = 1  # Allows adding extra budget items


class EventBudgetAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'total_amount')  # Columns displayed in admin
    search_fields = ('title', 'event_date')  # Search by title or date
    list_filter = ('event_date',)  # Filter by date
    ordering = ('-event_date',)  # Sort by most recent event
    inlines = [BudgetItemInline]  # Allows inline editing of budget items


admin.site.register(EventBudget, EventBudgetAdmin)


class AttendeeInline(admin.TabularInline):
    model = Attendee
    extra = 1


class EventAttendanceAdmin(admin.ModelAdmin):
    list_display = ('event_name', 'event_date', 'event_place')
    inlines = [AttendeeInline]


admin.site.register(EventAttendance, EventAttendanceAdmin)
# admin.site.register(Attendee)
