from django.urls import path

from core import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('cases/', views.UserCaseListView.as_view(), name='case-list'),
    path('cases/create/', views.UserCaseCreateView.as_view(), name='case-create'),
    # path('cases/<int:pk>/', views.UserCaseDetailView.as_view(), name='case-detail'),
    path(
        'cases/<int:pk>/update/', views.UserCaseUpdateView.as_view(), name='case-update'
    ),
    path(
        'cases/<int:pk>/delete/', views.UserCaseDeleteView.as_view(), name='case-delete'
    ),
    path('clients/', views.UserClientListView.as_view(), name='client-list'),
    path('advocates/', views.AdvocateListView.as_view(), name='advocate-list'),
    path('clients/create/', views.UserClientCreateView.as_view(), name='client-create'),
    # path('clients/<int:pk>/', views.UserClientDetailView.as_view(), name='client-detail'),
    path(
        'clients/<int:pk>/update/',
        views.UserClientUpdateView.as_view(),
        name='client-update',
    ),
    path(
        'clients/<int:pk>/delete/',
        views.UserClientDeleteView.as_view(),
        name='client-delete',
    ),
    path('courts/', views.CourtListView.as_view(), name='court-list'),
    path('courts/create/', views.CourtCreateView.as_view(), name='court-create'),
    # # path('clients/<int:pk>/', views.UserClientDetailView.as_view(), name='court-detail'),
    path(
        'courts/<int:pk>/update/',
        views.CourtUpdateView.as_view(),
        name='court-update',
    ),
    path(
        'courts/<int:pk>/delete/',
        views.CourtDeleteView.as_view(),
        name='court-delete',
    ),
    path('payments/', 
         views.payments, 
         name='payments'),
    path('calendar/', 
         views.calendar, 
         name='calendar'),
]
