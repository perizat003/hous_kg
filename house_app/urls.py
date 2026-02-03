from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import *

router = DefaultRouter()
router.register('user_profile', UserProfileViewSet, basename='user_profile')
router.register('property', PropertyViewSet, basename='property')
router.register('review', ReviewViewSet, basename='reviews')


urlpatterns =[
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('predict/', PredictPrice.as_view(), name='predict_price')
]

