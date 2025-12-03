from django.urls import path
from .views import (RegisterAPI, LoginAPI, login_page, register_page, home_page, ResetPasswordAPI,
                    PlaceDetailAPI, logout_page)

urlpatterns = [
    path('', login_page, name='root_login'),
    path('login/', login_page, name='login'),
    path('register/', register_page, name='register'),
    path('home/', home_page, name='home'),
    path('logout/', logout_page, name='logout'),

    # APIView Endpoints
    path('api/register/', RegisterAPI.as_view()),
    path('api/login/', LoginAPI.as_view()),
    path('api/reset-password/', ResetPasswordAPI.as_view()),
    path('api/place/', PlaceDetailAPI.as_view(), name='place_list_create'),
    path('api/place/<int:pk>/', PlaceDetailAPI.as_view()),
]
