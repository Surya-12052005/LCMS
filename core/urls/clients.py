from django.urls import path

from core.views.clients import (
    ClientCreateView,
    ClientDeleteView,
    ClientListView,
    ClientUpdateView,
)

app_name = 'clients'

urlpatterns = [
    path('', ClientListView.as_view(), name='list'),
    path('create/', ClientCreateView.as_view(), name='create'),
    # path('<int:pk>/', ClientDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', ClientUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', ClientDeleteView.as_view(), name='delete'),
]
