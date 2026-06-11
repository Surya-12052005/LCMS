from django.urls import path

from core import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('cases/', views.UserCaseListView.as_view(), name='cases'),
    path(
        'cases/<int:pk>/delete/', views.UserCaseDeleteView.as_view(), name='case-delete'
    ),
    path(
        'cases/<int:pk>/edit/', views.UserCaseUpdateView.as_view(), name='case-update'
    ),
    path('cases/new/', views.UserCaseCreateView.as_view(), name='case-create'),
    path(
        'clients/<int:pk>/delete/',
        views.UserClientDeleteView.as_view(),
        name='client-delete',
    ),
    path(
        'clients/<int:pk>/edit/',
        views.UserClientUpdateView.as_view(),
        name='client-update',
    ),
    path('clients/new/', views.UserClientCreateView.as_view(), name='client-create'),
    path('clients/', views.UserClientListView.as_view(), name='clients'),
]
