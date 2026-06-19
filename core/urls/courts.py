from django.urls import path

from core.views.courts import (
    CourtCreateView,
    CourtDeleteView,
    CourtListView,
    CourtUpdateView,
)

urlpatterns = [
    path('', CourtListView.as_view(), name='court-list'),
    path('create/', CourtCreateView.as_view(), name='court-create'),
    # path('<int:pk>/', CourtDetailView.as_view(), name='court-detail'),
    path('<int:pk>/update/', CourtUpdateView.as_view(), name='court-update'),
    path('<int:pk>/delete/', CourtDeleteView.as_view(), name='court-delete'),
]
