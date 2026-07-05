from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import ImageUploadViewSet, AnnotationViewSet

router = SimpleRouter()
router.register(r'images', ImageUploadViewSet, basename='uploaded-image')
router.register(r'polygons', AnnotationViewSet, basename='annotation')

urlpatterns = [
    path('', include(router.urls)),
]