from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Your Admin Panel"
admin.site.index_title = "Welcome to your admin panel"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Authantication_App.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
