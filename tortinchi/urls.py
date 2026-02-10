from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (Salom1View, Salom2View, Salom3View, Salom4View, Salom5View)

router = DefaultRouter()
router.register(r'1', Salom1View, basename='salom1')
router.register(r'2', Salom2View, basename='salom2')
router.register(r'3', Salom3View, basename='salom3')
router.register(r'4', Salom4View, basename='salom4')
router.register(r'5', Salom5View, basename='salom5')

urlpatterns = [
    path('', include(router.urls)),
]