from django.urls import path

from core.views.hearing_purpose import (
    HearingPurposeCreateView,
    HearingPurposeDeleteView,
    HearingPurposeListView,
    HearingPurposeUpdateView,
)

app_name = 'hearing_purpose'

urlpatterns = [
    path('', HearingPurposeListView.as_view(), name='list'),
    path('create/', HearingPurposeCreateView.as_view(), name='create'),
    # path('<int:pk>/', HearingPurposeDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', HearingPurposeUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', HearingPurposeDeleteView.as_view(), name='delete'),
]
