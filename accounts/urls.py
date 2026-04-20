from django.urls import path
from . import views, profile_views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('profile/edit/', profile_views.profile_edit_view, name='profile_edit'),
    path('saved-jobs/', views.saved_jobs_view, name='saved_jobs'),
    path('jobs/<int:job_id>/save/', views.toggle_save_job, name='toggle_save_job'),
]
