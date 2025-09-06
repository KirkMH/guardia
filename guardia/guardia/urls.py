from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('patients.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login_admin'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    # Add this to serve static files from the static directory
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static')
