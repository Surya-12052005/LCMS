from django.urls import path

from core.views.case_type import (
    CaseTypeCreateView,
    CaseTypeDeleteView,
    CaseTypeListView,
    CaseTypeUpdateView,
)

app_name = 'case_type'

urlpatterns = [
    path('', CaseTypeListView.as_view(), name='list'),
    path('create/', CaseTypeCreateView.as_view(), name='create'),
    # path('<int:pk>/', CaseTypeDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', CaseTypeUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', CaseTypeDeleteView.as_view(), name='delete'),
]
