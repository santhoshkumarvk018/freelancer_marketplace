from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('<int:job_id>/', views.messages_list, name='messages_list'),
]
