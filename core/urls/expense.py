from django.urls import path

from core.views.expense import (
    ExpenseCreateView,
    ExpenseDeleteView,
    ExpenseListView,
    ExpenseUpdateView,
)

app_name = 'expense'

urlpatterns = [
    path('', ExpenseListView.as_view(), name='list'),
    path('create/', ExpenseCreateView.as_view(), name='create'),
    # path('<int:pk>/', ExpenseDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', ExpenseUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', ExpenseDeleteView.as_view(), name='delete'),
]
