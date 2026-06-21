from django.urls import path

from core.views.case import (
    CaseCreateView,
    CaseDeleteView,
    CaseListView,
    CaseUpdateView,
)

app_name = 'case'

urlpatterns = [
    path('', CaseListView.as_view(), name='list'),
    path('create/', CaseCreateView.as_view(), name='create'),
    # path('<int:pk>/', CaseDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', CaseUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', CaseDeleteView.as_view(), name='delete'),
]
