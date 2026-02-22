

from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_page, name='register_page'),
    path('login/', login_page, name='login_page'),
    path('logout/', Logout, name='Logout'),
    path('dashboard/', Dashboard_page, name='Dashboard_page'),
    path('profile/', profile_page, name='profile_page'),
    path('update_profile/', update_profile, name='update_profile'),

]
