from django.urls import path

from core.views.hearings import (
    HearingCreateView,
    HearingDeleteView,
    HearingListView,
    HearingUpdateView,
)

urlpatterns = [
    path('', HearingListView.as_view(), name='hearing-list'),
    path('create/', HearingCreateView.as_view(), name='hearing-create'),
    # path('<int:pk>/', HearingDetailView.as_view(), name='hearing-detail'),
    path('<int:pk>/update/', HearingUpdateView.as_view(), name='hearing-update'),
    path('<int:pk>/delete/', HearingDeleteView.as_view(), name='hearing-delete'),
]
