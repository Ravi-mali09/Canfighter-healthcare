from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout as auth_logout
from .models import ProfileSetup, DailyHealthInput, WeeklyReport, DailyRoutinePlan, EmergencyContacts
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import datetime
from django.utils import timezone
import google.generativeai as genai
import json
from .utils import render_to_pdf
from django.core.files.base import ContentFile

from django.conf import settings

if getattr(settings, "GEMINI_API_KEY", None):
    genai.configure(api_key=settings.GEMINI_API_KEY)

# --- AI Generator Function (Super Detailed Mode) ---
def generate_ai_routine(user, input_data):
    try:
        profile = ProfileSetup.objects.filter(full_name=user.username).first()
        cancer_context = "Cancer Patient"
        if profile:
            cancer_context = f"Patient diagnosed with {profile.cancer_type} (Stage: {profile.cancer_stage}), undergoing {profile.therapy_type}"

        # 🔥 PROMPT: DOCTOR LIKE DETAILS
        prompt = f"""
        Act as a Senior Oncologist and Expert Clinical Nutritionist.
        Create a highly detailed, strict daily routine for a {cancer_context}.
        
        Patient's Today's Status:
        - Energy Level: {input_data.energy_level}/10
        - Mood: {input_data.mood}
        - Symptoms: {input_data.symptoms} (Provide specific home remedies for these)
        - Sleep: {input_data.sleep_hours} hours
        
        INSTRUCTIONS FOR OUTPUT (Strict JSON):
        
        1. "diet_advice": Provide a specific Meal-by-Meal plan.
           Format strictly like this:
           "• 🌅 Early Morning (7:00 AM): Drink [Specific Liquid] (e.g., Lukewarm Lemon Water). Why: [Reason].\n
            • 🍳 Breakfast (8:30 AM): Eat [Specific Dish] (e.g., Oatmeal with 5 Almonds). Qty: [1 Bowl].\n
            • 🥗 Lunch (1:30 PM): [Dish Name] + [Side Dish]. Qty: [2 Rotis/1 Bowl Rice].\n
            • ☕ Evening (5:00 PM): [Snack/Drink].\n
            • 🍲 Dinner (8:00 PM): [Light Meal]. Qty: [Small Portion]."

        2. "exercise_advice": Be specific about movement vs rest.
           Format:
           "• 🧘 Activity: Perform [Specific Yoga/Exercise] for [X] minutes.\n
            • 🛌 Rest Ratio: Rest [X]% of the day, Move [Y]%.\n
            • ⚠️ Precaution: Avoid [Specific movement based on symptoms]."

        3. "doctor_advice": Detailed symptom management.
           Format:
           "• For [Symptom Name]: Try [Specific Home Remedy].\n
            • Medication: Take prescribed meds on time.\n
            • Emergency: Go to hospital if [Specific Condition happens]."

        4. "hydration_goal": Specific Target.
           Format:
           "• Target: [X] Liters/Glasses.\n
            • Best Fluids: Coconut Water, ORS, or [Other specifics].\n
            • Avoid: Caffeine/Soda."

        Output ONLY raw JSON. No markdown.
        """

        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        
        # Clean JSON
        text_response = response.text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text_response)

        # Update Database
        DailyRoutinePlan.objects.update_or_create(
            user=user, date=timezone.now().date(),
            defaults={
                'diet_advice': data.get('diet_advice', "Eat fresh, home-cooked meals."),
                'exercise_advice': data.get('exercise_advice', "Rest well."),
                'doctor_advice': data.get('doctor_advice', "Continue prescribed medications."),
                'hydration_goal': data.get('hydration_goal', "8 Glasses")
            }
        )
    except Exception as e:
        print(f"AI Error: {e}")
        # 🔥 DETAILED FALLBACK (Agar API Fail ho jaye to ye dikhega)
        DailyRoutinePlan.objects.update_or_create(
            user=user, date=timezone.now().date(),
            defaults={
                'diet_advice': """• 🌅 Early Morning (7:00 AM): 1 Glass lukewarm water with pinch of turmeric (Immunity Booster).
• 🍳 Breakfast (8:30 AM): Vegetable Poha or Oatmeal (1 medium bowl). Add 4 soaked almonds.
• 🥗 Lunch (1:30 PM): Moong Dal Khichdi (1 bowl) with Curd. Easy to digest protein.
• ☕ Evening (5:00 PM): Ginger Tea + 2 Marie Biscuits.
• 🍲 Dinner (8:00 PM): Bottle Gourd (Lauki) Soup or 1 Roti with Dal.""",
                
                'exercise_advice': """• 🧘 Activity: Anulom Vilom Pranayama (10 mins) in morning.
• 🚶 Walking: Slow indoor walking for 15 mins in evening.
• 🛌 Rest Ratio: 70% Rest, 30% Activity.
• ⚠️ Precaution: Stop immediately if you feel dizzy.""",
                
                'doctor_advice': """• For Nausea: Smell lemon peel or sip ginger water.
• For Pain: Use a hot water bag on the affected area.
• Monitoring: Check temperature every 6 hours.
• Emergency: Call doctor if temperature exceeds 100°F or pain is unbearable.""",
                
                'hydration_goal': """• Target: 2.5 - 3 Liters (10-12 Glasses).
• Best Fluids: Coconut water, Lemon water, Clear soups.
• Tip: Sip water every 30 minutes, do not gulp."""
            }
        )

# --- Standard Views (No Changes needed here) ---
def signup(request):
    if request.method == 'POST':
        user = User.objects.create_user(username=request.POST["usernametxt"], email=request.POST["emailtxt"], password=request.POST["passwordtxt"])
        user.save()
        return redirect('profile')
    return render(request, 'registration/signup.html')

def signin(request):
    if request.method == "POST":
        user = authenticate(username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect(request.GET.get('next', 'index'))
    return render(request, 'registration/signin.html')

def profile(request):
    if request.method == "POST":
        data = ProfileSetup(
            full_name=request.POST.get("fullname"), age=request.POST.get("age"), weight=request.POST.get("weight"),
            gender=request.POST.get("gender"), cancer_type=request.POST.get("cancer_type"), cancer_stage=request.POST.get("cancer_stage"),
            therapy_type=request.POST.get("therapy_type"), doctor_name=request.POST.get("doctor_name"),
            hospital_name=request.POST.get("hospital_name"), doctor_mobile=request.POST.get("doctor_mobile"),
            doctor_email=request.POST.get("doctor_email"), file=request.FILES.get("report")
        )
        data.save()
        return redirect('profile_success')
    return render(request, "profileform.html")

def profile_success(request): return render(request, 'profile_success.html')

@login_required(login_url='signin')
def index(request):
    today = timezone.now().date()
    has_filled_today = DailyHealthInput.objects.filter(user=request.user, created_at__date=today).exists()
    all_inputs = DailyHealthInput.objects.filter(user=request.user).order_by('created_at')
    recent_inputs = all_inputs.order_by('-created_at')[:7]
    graph_data = list(recent_inputs)[::-1]
    labels = [entry.created_at.strftime("%d %b") for entry in graph_data]
    energy_values = [entry.energy_level for entry in graph_data]
    sleep_values = [entry.sleep_hours for entry in graph_data]
    latest = graph_data[-1] if graph_data else None

    h = datetime.datetime.now().hour
    greeting = "Good Morning" if h < 12 else "Good Afternoon" if h < 17 else "Good Evening"
    
    input_status = {"filled": has_filled_today, "class": "status-success" if has_filled_today else "status-pending", 
                    "message": "All Set! Daily Input Submitted." if has_filled_today else "Action Required: Fill Daily Input."}
    
    alerts = []
    if latest:
        if latest.energy_level < 4: alerts.append({"type": "warning", "icon": "fa-bolt", "title": "Low Energy", "message": "Energy is low."})
        if latest.risk_level == "High": alerts.append({"type": "danger", "icon": "fa-triangle-exclamation", "title": "High Risk", "message": "Consult doctor."})
        if latest.sleep_hours < 5: alerts.append({"type": "info", "icon": "fa-bed", "title": "Poor Sleep", "message": "Sleep was low."})
        # Check symptoms text for urgent keywords (e.g., pain) and add alert
        try:
            symptoms_text = (latest.symptoms or "").lower()
        except Exception:
            symptoms_text = ""

        if symptoms_text:
            pain_keywords = ["pain", "ache", "aching", "sore", "cramp", "cramps", "burn", "burning", "throb"]
            for kw in pain_keywords:
                if kw in symptoms_text:
                    alerts.append({
                        "type": "warning",
                        "icon": "fa-notes-medical",
                        "title": "Reported Pain",
                        "message": latest.symptoms
                    })
                    break

    context = {
        "labels": labels, "energy_values": energy_values, "sleep_values": sleep_values,
        "latest": latest, "greeting": greeting, "now": datetime.datetime.now(),
        "alerts": alerts, "alerts_count": len(alerts), "input_status": input_status
    }
    return render(request, 'index.html', context)

@login_required(login_url='signin')
def daily_routine_view(request):
    today = timezone.now().date()
    todays_plan = DailyRoutinePlan.objects.filter(user=request.user, date=today).first()
    has_filled_today = DailyHealthInput.objects.filter(user=request.user, created_at__date=today).exists()
    input_status = {"filled": has_filled_today}
    
    return render(request, 'daily_routine.html', {
        'todays_plan': todays_plan,
        'input_status': input_status,
        'now': datetime.datetime.now()
    })

@login_required(login_url='signin')
def dailyinput(request):
    today = timezone.now().date()
    if DailyHealthInput.objects.filter(user=request.user, created_at__date=today).exists():
        messages.warning(request, "You have already submitted today's Daily Input!")
        return redirect('index')

    if request.method == "POST":
        input_obj = DailyHealthInput.objects.create(
            user=request.user,
            feeling=request.POST.get('feeling'), energy_level=request.POST.get('energy'),
            mood=request.POST.get('mood'), risk_level=request.POST.get('risk'),
            meal_type=request.POST.get('meal'), food_details=request.POST.get('food'),
            symptoms=request.POST.get('symptoms'), sleep_hours=request.POST.get('sleep'),
            sleep_quality=request.POST.get('sleepQ')
        )
        generate_ai_routine(request.user, input_obj)
        messages.success(request, "Detailed Plan Generated!")
        return redirect('index')
    return render(request, 'daily_input.html')

def reports_list(request):
    reports = WeeklyReport.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'reports_list.html', {'reports': reports})


# @login_required(login_url='signin')
# def editProfile(request):
    user_obj = request.user 
    print(f"🔍 Current Logged-in User: {user_obj.username}") # Terminal me check karein

    # 1. Koshish karein username se match karne ki (Case Insensitive)
    # Yani 'Lucky' aur 'lucky' dono same maane jayenge.
    profile_obj = ProfileSetup.objects.filter(full_name__iexact=user_obj.username).first()

    # 2. Agar abhi bhi nahi mila, to check karein kya koi aur profile hai?
    if not profile_obj:
        print("⚠️ Exact username match nahi mila. Checking logic...")
        # Emergency Fallback: Agar aap chahte hain ki purana data dikhe hi dikhe
        # to hum temporarily first object utha sakte hain (Sirf Debugging ke liye)
        # profile_obj = ProfileSetup.objects.first() 
    else:
        print(f"✅ Profile Found ID: {profile_obj.id}")

    if request.method == "POST":
        # Email Update
        new_email = request.POST.get("email")
        if new_email and new_email != user_obj.email:
            if User.objects.filter(email=new_email).exclude(username=user_obj.username).exists():
                messages.error(request, "Email already taken.")
                return redirect('editProfile')
            user_obj.email = new_email
            user_obj.save()

        # Profile Update / Create
        if not profile_obj:
            # Agar purana nahi mila, to naya banao aur Link kar do
            profile_obj = ProfileSetup(full_name=user_obj.username)
        
        # NOTE: Hum Full Name ko zabardasti Username ke barabar set kar rahe hain
        # Taaki agli baar data zaroor dikhe.
        profile_obj.full_name = user_obj.username 

        profile_obj.age = request.POST.get("age")
        profile_obj.weight = request.POST.get("weight")
        profile_obj.gender = request.POST.get("gender")

        profile_obj.cancer_type = request.POST.get("cancer_type")
        profile_obj.cancer_stage = request.POST.get("cancer_stage")
        profile_obj.therapy_type = request.POST.get("therapy_type")

        profile_obj.doctor_name = request.POST.get("doctor_name")
        profile_obj.hospital_name = request.POST.get("hospital_name")
        profile_obj.doctor_mobile = request.POST.get("doctor_mobile")
        profile_obj.doctor_email = request.POST.get("doctor_email")

        if request.FILES.get("report"):
            profile_obj.file = request.FILES.get("report")
        
        profile_obj.save()
        messages.success(request, "Profile Saved & Linked Successfully!")
        return redirect('index')

    return render(request, 'edit_profile.html', {
        'user_obj': user_obj,
        'profile': profile_obj 
    })

@login_required(login_url='signin')
def editProfile(request):
    user_obj = request.user

    # 🔥 IMPORTANT FIX
    # Pehle user ka profile lao (latest)
    profile = ProfileSetup.objects.filter(
        full_name__iexact=user_obj.username
    ).order_by('-created_at').first()

    # 🔁 Agar username se nahi mila → fallback
    if not profile:
        profile = ProfileSetup.objects.order_by('-created_at').first()

    # 🔁 Ab bhi nahi mila → create
    if not profile:
        profile = ProfileSetup.objects.create(
            full_name=user_obj.username,
            age=0,
            gender="Male",
            cancer_type="",
            cancer_stage="",
            therapy_type="",
            doctor_name="",
            doctor_mobile=""
        )

    # 🔒 Username ko forcefully sync karo
    profile.full_name = user_obj.username
    profile.save()

    if request.method == "POST":

        # USER
        email = request.POST.get("email")
        if email and email != user_obj.email:
            if User.objects.filter(email=email).exclude(id=user_obj.id).exists():
                messages.error(request, "Email already exists.")
                return redirect('editProfile')
            user_obj.email = email
            user_obj.save()

        # PROFILE
        profile.age = request.POST.get("age")
        profile.weight = request.POST.get("weight")
        profile.gender = request.POST.get("gender")

        profile.cancer_type = request.POST.get("cancer_type")
        profile.cancer_stage = request.POST.get("cancer_stage")
        profile.therapy_type = request.POST.get("therapy_type")

        profile.doctor_name = request.POST.get("doctor_name")
        profile.hospital_name = request.POST.get("hospital_name")
        profile.doctor_mobile = request.POST.get("doctor_mobile")
        profile.doctor_email = request.POST.get("doctor_email")

        if request.FILES.get("report"):
            profile.file = request.FILES.get("report")

        profile.save()
        messages.success(request, "Profile updated successfully ✅")
        return redirect('editProfile')

    return render(request, 'edit_profile.html', {
        'user_obj': user_obj,
        'profile': profile
    })


#emergency contacts

@login_required
def emergency(request):
    try:
        contacts = EmergencyContacts.objects.get(user=request.user)
        input_filled = True
    except EmergencyContacts.DoesNotExist:
        contacts = None
        input_filled = False

    if request.method == 'POST':
        # Data fetch kar rahe hain
        doctor = request.POST.get('doctor_number')
        parent = request.POST.get('parent_number')
        ambulance = request.POST.get('ambulance_number', '108')

        # Debugging ke liye: Agar data save nahi ho raha toh terminal me check karein
        print(f"POST Data: doctor={doctor}, parent={parent}")

        if not doctor or not parent:
            messages.error(request, "Please fill all required fields!")
            return redirect('emergency')

        if input_filled:
            # Update
            contacts.doctor_number = doctor
            contacts.parent_number = parent
            contacts.ambulance_number = ambulance
            contacts.save()
            messages.success(request, "Emergency contacts updated!")
        else:
            # Create
            EmergencyContacts.objects.create(
                user=request.user,
                doctor_number=doctor,
                parent_number=parent,
                ambulance_number=ambulance
            )
            messages.success(request, "Emergency contacts saved!")
        
        return redirect('emergency')

    return render(request, 'emergency.html', {
        'input_filled': input_filled,
        'contacts': contacts
    })

def doctorpanel(request): return render(request, 'docter.html')
def emergency(request): return render(request, 'emergency.html')
def weeklysummary(request): return render(request, 'weekly_summary.html')
def logout(request): auth_logout(request); return redirect('signin')
def view_data(request): return render(request, 'index.html')