from django.urls import path

from core.views.advocate import (
    AdvocateCreateView,
    AdvocateDeleteView,
    AdvocateListView,
    AdvocateUpdateView,
)

app_name = 'advocate'

urlpatterns = [
    path('', AdvocateListView.as_view(), name='list'),
    path('create/', AdvocateCreateView.as_view(), name='create'),
    # path('<int:pk>/', AdvocateDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', AdvocateUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', AdvocateDeleteView.as_view(), name='delete'),
]
