
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .api_views import SiswaViewSet


router = DefaultRouter()

router.register(
    r'siswa',
    SiswaViewSet,
    basename='api-siswa'
)

urlpatterns = [
    path('', include(router.urls)),
]
