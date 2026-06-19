from django.urls import path

from core.views.case_type import (
    CaseTypeCreateView,
    CaseTypeDeleteView,
    CaseTypeListView,
    CaseTypeUpdateView,
)

urlpatterns = [
    path('', CaseTypeListView.as_view(), name='case-type-list'),
    path('create/', CaseTypeCreateView.as_view(), name='case-type-create'),
    # path('<int:pk>/', CaseTypeDetailView.as_view(), name='case-type-detail'),
    path(
        '<int:pk>/update/', CaseTypeUpdateView.as_view(), name='case-type-update'
    ),
    path(
        '<int:pk>/delete/', CaseTypeDeleteView.as_view(), name='case-type-delete'
    ),
]
