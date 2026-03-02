

from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_page, name='register_page'),
    path('login/', login_page, name='login_page'),
    path('logout/', Logout, name='Logout'),
    path('dashboard/', Dashboard_page, name='Dashboard_page'),
    path('profile/', profile_page, name='profile_page'),
    path('update_profile/', update_profile, name='update_profile'),
    path('add_category/', add_category, name='add_category'),
    path('category_list/', category_list, name='category_list'),

    path('job-post/', job_post, name='job_post'),
    path('job-list/', job_list, name='job_list'),
    path('job_search/', job_search, name='job_search'),
    path('apply_job/<str:job_id>', apply_job, name='apply_job'),
    path('applicants_list/<str:job_id>', applicants_list, name='applicants_list'),
    path('applied_job_list', applied_job_list, name='applied_job_list'),
    path('edit_job/<str:job_id>', edit_job, name='edit_job'),
    path('delete_job/<str:job_id>', delete_job, name='delete_job'),
    path('withdraw/<int:app_id>/', withdraw_application, name='withdraw_application'),
    path('recruiter_applicants/', recruiter_applicants, name='recruiter_applicants'),
    path('change_status/<int:app_id>/<str:status>/', change_status, name='change_status'),
    path('admin_dashboard/', admin_dashboard, name='admin_dashboard'),
    path('skill_match/', skill_match, name='skill_match'),


]
