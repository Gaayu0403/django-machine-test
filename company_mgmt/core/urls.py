from django.urls import path
from . import views

urlpatterns = [
    # Clients
    path('clients/', views.ClientListCreateView.as_view(), name='client-list-create'),
    path('clients/<int:pk>/', views.ClientRetrieveUpdateDeleteView.as_view(), name='client-detail'),

    # Projects
    path('clients/<int:client_id>/projects/', views.ProjectCreateView.as_view(), name='project-create'),
    path('projects/', views.ProjectListView.as_view(), name='user-projects'),
]
