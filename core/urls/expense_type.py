from django.urls import path

from core.views.expense_type import (
    ExpenseTypeCreateView,
    ExpenseTypeDeleteView,
    ExpenseTypeListView,
    ExpenseTypeUpdateView,
)

app_name = 'expense_type'

urlpatterns = [
    path('', ExpenseTypeListView.as_view(), name='list'),
    path('create/', ExpenseTypeCreateView.as_view(), name='create'),
    # path('<int:pk>/', ExpenseTypeDetailView.as_view(), name='detail'),
    path(
        '<int:pk>/update/', ExpenseTypeUpdateView.as_view(), name='update'
    ),
    path(
        '<int:pk>/delete/', ExpenseTypeDeleteView.as_view(), name='delete'
    ),
]
