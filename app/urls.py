from django.urls import path

from .views import student,studentEdit,RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView,TokenVerifyView



urlpatterns = [
    path('api/',student.as_view(),name='student'),
    path('api/edit/<int:pk>',studentEdit.as_view(),name='edit'),



    path('api/register',RegisterView.as_view(),name='register'),
    path('api/login',TokenObtainPairView.as_view(),name='tokenobtainview'),
    path('api/refresh',TokenRefreshView.as_view(), name="token_refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="token_verify")

]