from django.urls import path

from core.views.client_side import (
    ClientSideCreateView,
    ClientSideDeleteView,
    ClientSideListView,
    ClientSideUpdateView,
)

app_name = 'client_side'

urlpatterns = [
    path('', ClientSideListView.as_view(), name='list'),
    path('create/', ClientSideCreateView.as_view(), name='create'),
    # path('<int:pk>/', ClientSideDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', ClientSideUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', ClientSideDeleteView.as_view(), name='delete'),
]
