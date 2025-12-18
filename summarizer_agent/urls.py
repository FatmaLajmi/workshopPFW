from django.urls import path

from . import views

app_name = "summarizer_agent"

urlpatterns = [
	path('info/', views.get_agent_card, name='agent_info'),
	path('tasks/', views.handle_task, name='handle_task'),
    path('interface/', views.interface_client, name='interface_client'),
]

