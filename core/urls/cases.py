from django.urls import path
from django.views.decorators.cache import cache_page

from core.views.cases import CaseCreateView, CaseDeleteView, CaseListView, CaseUpdateView  

urlpatterns = [
    #cache_page caches for 15 minutes : 60 seconds * 15
    path('', cache_page(60 * 15)(CaseListView.as_view()), name='case-list'),
    path('create/', CaseCreateView.as_view(), name='case-create'),
    # path('<int:pk>/', CaseDetailView.as_view(), name='case-detail'),
    path('<int:pk>/update/', CaseUpdateView.as_view(), name='case-update'),
    path('<int:pk>/delete/', CaseDeleteView.as_view(), name='case-delete'),
]
