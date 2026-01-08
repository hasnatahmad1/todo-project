from django.contrib import admin
from django.urls import path, include
from api.views import UserRegistrationView, EmailTokenObtainPairView, UserViewSet, NoteViewSet
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

# Existing routers
router1 = DefaultRouter()
router1.register('user', UserViewSet, basename='user')

# New router for notes
router2 = DefaultRouter()
router2.register(r'notes', NoteViewSet, basename='notes')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router1.urls)),          # user viewset
    path('', include(router2.urls)),          # notes viewset
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('token/', EmailTokenObtainPairView.as_view(), name='token'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
