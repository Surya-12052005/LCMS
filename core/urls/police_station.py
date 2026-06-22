from django.urls import path

from core.views.police_station import (
    PoliceStationCreateView,
    PoliceStationDeleteView,
    PoliceStationListView,
    PoliceStationUpdateView,
)

app_name = 'police_station'

urlpatterns = [
    path('', PoliceStationListView.as_view(), name='list'),
    path('create/', PoliceStationCreateView.as_view(), name='create'),
    # path('<int:pk>/', PoliceStationDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', PoliceStationUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', PoliceStationDeleteView.as_view(), name='delete'),
]
