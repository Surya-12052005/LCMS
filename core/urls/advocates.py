from django.urls import path

from core.views.advocates import (
    AdvocateCreateView,
    AdvocateDeleteView,
    AdvocateListView,
    AdvocateUpdateView,
)

urlpatterns = [
    path('', AdvocateListView.as_view(), name='advocate-list'),
    path('create/', AdvocateCreateView.as_view(), name='advocate-create'),
    # path('<int:pk>/', AdvocateDetailView.as_view(), name='advocate-detail'),
    path('<int:pk>/update/', AdvocateUpdateView.as_view(), name='advocate-update'),
    path('<int:pk>/delete/', AdvocateDeleteView.as_view(), name='advocate-delete'),
]
