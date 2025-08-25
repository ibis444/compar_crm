from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from os import getenv

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
    path(getenv("ADMIN_URL"), admin.site.urls),
    path('attendance/', include('attendance.urls')),
    path('core/', include('core.urls')),
    path('courses/', include('courses.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('notifications/', include('notifications.urls')),
    path('payments/', include('payments.urls')),
    path('students/', include('students.urls')),
    path('users/', include('users.urls')),
]

# Media faylları üçün
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
