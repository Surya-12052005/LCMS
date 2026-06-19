from django.urls import path

from core.views.payment import (
    PaymentCreateView,
    PaymentDeleteView,
    PaymentListView,
    PaymentUpdateView,
)

app_name = 'payment'

urlpatterns = [
    path('', PaymentListView.as_view(), name='list'),
    path('create/', PaymentCreateView.as_view(), name='create'),
    # path('<int:pk>/', PaymentDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', PaymentUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', PaymentDeleteView.as_view(), name='delete'),
]
