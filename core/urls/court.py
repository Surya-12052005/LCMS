from django.urls import path

from core.views.court import (
    CourtCreateView,
    CourtDeleteView,
    CourtListView,
    CourtUpdateView,
)

app_name = 'court'

urlpatterns = [
    path('', CourtListView.as_view(), name='list'),
    path('create/', CourtCreateView.as_view(), name='create'),
    # path('<int:pk>/', CourtDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', CourtUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', CourtDeleteView.as_view(), name='delete'),
]
