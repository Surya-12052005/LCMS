from django.urls import path

from core.views.hearing import (
    HearingCreateView,
    HearingDeleteView,
    HearingListView,
    HearingUpdateView,
)

app_name = 'hearing'

urlpatterns = [
    path('', HearingListView.as_view(), name='list'),
    path('create/', HearingCreateView.as_view(), name='create'),
    # path('<int:pk>/', HearingDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', HearingUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', HearingDeleteView.as_view(), name='delete'),
]
