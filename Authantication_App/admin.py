from django.contrib import admin
from .models import ProfileSetup, DailyHealthInput,WeeklyReport,DailyRoutinePlan,EmergencyContacts

admin.site.register(ProfileSetup)
admin.site.register(DailyHealthInput)
admin.site.register(WeeklyReport)
admin.site.register(DailyRoutinePlan)
admin.site.register(EmergencyContacts)