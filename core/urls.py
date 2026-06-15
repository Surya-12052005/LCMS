from django.urls import path

from core.views.advocates import *
from core.views.auths import *
from core.views.cases import *
from core.views.clients import *
from core.views.courts import *

urlpatterns = [
    path('', index, name='index'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('cases/', CaseListView.as_view(), name='case-list'),
    path('cases/create/', CaseCreateView.as_view(), name='case-create'),
    # path('cases/<int:pk>/', CaseDetailView.as_view(), name='case-detail'),
    path('cases/<int:pk>/update/', CaseUpdateView.as_view(), name='case-update'),
    path('cases/<int:pk>/delete/', CaseDeleteView.as_view(), name='case-delete'),
    path('clients/', ClientListView.as_view(), name='client-list'),
    path('clients/create/', ClientCreateView.as_view(), name='client-create'),
    # path('clients/<int:pk>/', UserClientDetailView.as_view(), name='client-detail'),
    path(
        'clients/<int:pk>/update/',
        ClientUpdateView.as_view(),
        name='client-update',
    ),
    path(
        'clients/<int:pk>/delete/',
        ClientDeleteView.as_view(),
        name='client-delete',
    ),
    path('courts/', CourtListView.as_view(), name='court-list'),
    path('courts/create/', CourtCreateView.as_view(), name='court-create'),
    # # path('clients/<int:pk>/', UserClientDetailView.as_view(), name='court-detail'),
    path(
        'courts/<int:pk>/update/',
        CourtUpdateView.as_view(),
        name='court-update',
    ),
    path(
        'courts/<int:pk>/delete/',
        CourtDeleteView.as_view(),
        name='court-delete',
    ),
    path('advocates/', AdvocateListView.as_view(), name='advocate-list'),
    path('advocates/create/', AdvocateCreateView.as_view(), name='advocate-create'),
    # # path('advocates/<int:pk>/', AdvocateDetailView.as_view(), name='advocate-detail'),
    path(
        'advocates/<int:pk>/update/',
        AdvocateUpdateView.as_view(),
        name='advocate-update',
    ),
    path(
        'advocates/<int:pk>/delete/',
        AdvocateDeleteView.as_view(),
        name='advocate-delete',
    ),
    path('payments/', payments, name='payments'),
    path('calendar/', calendar, name='calendar'),
]
