from django.contrib import admin
from .models import Donation

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('food', 'qty', 'location', 'time', 'status')
    list_filter = ('status', 'time')
    search_fields = ('food', 'location')
