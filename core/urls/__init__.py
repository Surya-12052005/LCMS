from django.urls import path, include

from core.views.auths import *


urlpatterns = [
    path('', index, name='index'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('payments/', payments, name='payments'),
    path('calendar/', calendar, name='calendar'),
    path('cases/', include('core.urls.cases')),
    path('clients/', include('core.urls.clients')),
    path('advocates/', include('core.urls.advocates')),
    path('courts/', include('core.urls.courts')),
    path('expenses/', include('core.urls.expenses')),
    path('hearings/', include('core.urls.hearings')),
]
