from django.urls import include, path

from core.views import auths

urlpatterns = [
    path('', auths.index, name='index'),
    path('login/', auths.CustomLoginView.as_view(), name='login'),
    path('logout/', auths.CustomLogoutView.as_view(), name='logout'),
    path('signup/', auths.SignUpView.as_view(), name='signup'),
    path('payments/', auths.payments, name='payments'),
    path('calendar/', auths.calendar, name='calendar'),
    path('cases/', include('core.urls.cases')),
    path('clients/', include(('core.urls.clients', 'clients'), namespace='clients')),
    path('advocates/', include('core.urls.advocates')),
    path('courts/', include('core.urls.courts')),
    path('expenses/', include('core.urls.expenses')),
    path('hearings/', include('core.urls.hearings')),
    path('expense-types/', include('core.urls.expense_types')),
    path('case-types/', include('core.urls.case_type')),
]
