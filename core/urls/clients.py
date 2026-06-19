from django.urls import path

from core.views.clients import (
    ClientCreateView,
    ClientDeleteView,
    ClientListView,
    ClientUpdateView,
)

urlpatterns = [
    path('', ClientListView.as_view(), name='client-list'),
    path('create/', ClientCreateView.as_view(), name='client-create'),
    # path('<int:pk>/', ClientDetailView.as_view(), name='client-detail'),
    path('<int:pk>/update/', ClientUpdateView.as_view(), name='client-update'),
    path('<int:pk>/delete/', ClientDeleteView.as_view(), name='client-delete'),
]
