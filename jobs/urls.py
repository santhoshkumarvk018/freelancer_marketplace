from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('browse/', views.browse_jobs, name='browse_jobs'),
    path('post/', views.post_job, name='post_job'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('<int:pk>/complete/', views.complete_job, name='complete_job'),
    path('categories/', views.categories_view, name='categories'),
]
