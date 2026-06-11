from django.urls import path

from core import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('cases/', views.UserCaseListView.as_view(), name='cases'),
    path('clients/<int:pk>/delete/', views.UserClientDeleteView.as_view(), name='client-delete'),
]
