from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .views import ImageUploadViewSet, AnnotationViewSet

router = SimpleRouter()

router.register(
    "images",
    ImageUploadViewSet,
    basename="images",
)

router.register(
    "polygons",
    AnnotationViewSet,
    basename="polygons",
)

urlpatterns = [
    path("", include(router.urls)),
]