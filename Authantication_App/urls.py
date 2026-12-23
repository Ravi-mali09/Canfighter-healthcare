from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.signin, name="signin"),
    path('signup/', views.signup, name="signup"),
    path('index/', views.index, name="index"),
    path('daily-routine/', views.daily_routine_view, name="daily_routine"), # ✅ New Page
    path('profile/', views.profile, name='profile'),
    path('profile_success/', views.profile_success, name="profile_success"),
    path('dailyinput/', views.dailyinput, name="dailyinput"),
    path('doctorpanel/', views.doctorpanel, name="doctorpanel"),
    path('emergency/', views.emergency, name="emergency"),
    path('weeklysummary/', views.weeklysummary, name="weeklysummary"),
    path('logout/', views.logout, name="logout"),
    path('editProfile/', views.editProfile, name='editProfile'),
    path('reports/', views.reports_list, name="reports_list"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)