from django.db import models
from django.contrib.auth.models import User

# 1. Profile Setup
class ProfileSetup(models.Model):
    full_name = models.CharField(max_length=90)
    age = models.PositiveIntegerField()
    weight = models.PositiveIntegerField(blank=True, null=True)
    gender = models.CharField(max_length=20)
    cancer_type = models.CharField(max_length=100)
    cancer_stage = models.CharField(max_length=50)
    therapy_type = models.CharField(max_length=50)
    doctor_name = models.CharField(max_length=70)
    hospital_name = models.CharField(max_length=100, blank=True)
    doctor_mobile = models.CharField(max_length=15)
    doctor_email = models.EmailField(blank=True)
    file = models.FileField(upload_to='files/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

# 2. Daily Health Input
class DailyHealthInput(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    feeling = models.CharField(max_length=50)
    energy_level = models.IntegerField()
    mood = models.CharField(max_length=50)
    risk_level = models.CharField(max_length=50)
    symptoms = models.TextField(blank=True, null=True) 
    other_problems = models.TextField(blank=True, null=True)
    meal_type = models.CharField(max_length=50)
    food_details = models.TextField(blank=True, null=True)
    sleep_hours = models.FloatField(blank=True, null=True)
    sleep_quality = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Input - {self.created_at.date()}"

# 3. Weekly Report
class WeeklyReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    pdf_file = models.FileField(upload_to='weekly_reports/')
    created_at = models.DateTimeField(auto_now_add=True)

# 4. 🔥 AI Routine Plan (Updated)
class DailyRoutinePlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    
    diet_advice = models.TextField()
    exercise_advice = models.TextField()
    doctor_advice = models.TextField()
    hydration_goal = models.CharField(max_length=100)
    
    # 🔥 NEW FIELDS to store Lists of data
    ai_warnings = models.JSONField(default=list)  # For Notification Bell
    health_issues = models.JSONField(default=list) # For Dashboard Section
    
    created_at = models.DateTimeField(auto_now_add=True)

#Emaergency 
class EmergencyContacts(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    doctor_number = models.CharField(max_length=20)
    parent_number = models.CharField(max_length=20)
    ambulance_number = models.CharField(max_length=20)
    seo_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} Contacts"