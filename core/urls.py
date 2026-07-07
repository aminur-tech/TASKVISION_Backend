from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def home_view(request):
    return JsonResponse({
        'message': 'TaskVision API is running',
        'endpoints': [
            '/admin/',
            '/api/auth/login/',
            '/api/auth/register/',
            '/api/auth/me/',
            '/api/tasks/',
            '/api/annotations/',
        ],
    })


urlpatterns = [
    path('', home_view, name='home'),
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/tasks/', include('tasks.urls')),
    path('api/annotations/', include('annotations.urls')), 
    path('api/annotations/images/', include('annotations.urls')), 
    
]

# Serves media uploads locally during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)