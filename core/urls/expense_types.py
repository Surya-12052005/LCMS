from django.urls import path

from core.views.expense_types import (
    ExpenseTypeCreateView,
    ExpenseTypeDeleteView,
    ExpenseTypeListView,
    ExpenseTypeUpdateView,
)

urlpatterns = [
    path('', ExpenseTypeListView.as_view(), name='expense-type-list'),
    path('create/', ExpenseTypeCreateView.as_view(), name='expense-type-create'),
    # path('<int:pk>/', ExpenseTypeDetailView.as_view(), name='expense-type-detail'),
    path(
        '<int:pk>/update/', ExpenseTypeUpdateView.as_view(), name='expense-type-update'
    ),
    path(
        '<int:pk>/delete/', ExpenseTypeDeleteView.as_view(), name='expense-type-delete'
    ),
]
