from rest_framework_simplejwt.views import TokenObtainPairView
from django.urls import path
from . import views

urlpatterns = [
    path('login/', TokenObtainPairView.as_view()),
    path('signup/', views.signup),
    path('me/', views.get_user),
]
