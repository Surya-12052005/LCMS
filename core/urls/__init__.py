from django.urls import include, path

from core.views import auth

urlpatterns = [
    path('', auth.index, name='index'),
    path('login/', auth.CustomLoginView.as_view(), name='login'),
    path('logout/', auth.CustomLogoutView.as_view(), name='logout'),

    # Signup is intentionally disabled.
    # path('signup/', auth.SignUpView.as_view(), name='signup'),
    
    path('cases/', include('core.urls.case')),
    path('clients/', include('core.urls.client')),
    path('advocates/', include('core.urls.advocate')),
    path('courts/', include('core.urls.court')),
    path('expenses/', include('core.urls.expense')),
    path('hearings/', include('core.urls.hearing')),
    path('hearing-purposes/', include('core.urls.hearing_purpose')),
    path('expense-types/', include('core.urls.expense_type')),
    path('case-types/', include('core.urls.case_type')),
    path('police-stations/', include('core.urls.police_station')),
    path('client-sides/', include('core.urls.client_side')),
    path('payments/', include('core.urls.payment')),
    path('calendar/', auth.calendar, name='calendar'),
    path("calendar/events/", auth.calendar_events, name="calendar-events"),
    path('configurations/', auth.configuration, name='configurations'),
]
