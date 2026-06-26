from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import HearingForm
from core.models import Hearing


class HearingListView(LoginRequiredMixin, ListView):
    model = Hearing
    context_object_name = 'hearings'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        from core.utils import get_current_date

        hearing_stats = self.request.user.hearings.aggregate(
            total_hearings=Count('id', distinct=True),
            upcoming_hearings=Count(
                'id', filter=Q(hearing_date__gte=get_current_date()), distinct=True
            ),
        )

        total_hearings = hearing_stats['total_hearings'] or 0
        upcoming_hearings = hearing_stats['upcoming_hearings'] or 0
        completed_hearings = total_hearings - upcoming_hearings

        if total_hearings == 0:
            hearing_upcoming_percent = 0
            hearing_completed_percent = 0
        else:
            hearing_upcoming_percent = round(
                (upcoming_hearings / total_hearings * 100), 1
            )
            hearing_completed_percent = round(
                (completed_hearings / total_hearings * 100), 1
            )

        context.update(
            {
                'total_hearings': total_hearings,
                'upcoming_hearings': upcoming_hearings,
                'completed_hearings': completed_hearings,
                'hearing_upcoming_percent': hearing_upcoming_percent,
                'hearing_completed_percent': hearing_completed_percent,
            }
        )

        return context

    def get_queryset(self):
        return self.request.user.hearings.all()


class HearingCreateView(LoginRequiredMixin, CreateView):
    model = Hearing
    form_class = HearingForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('hearing:list')


class HearingUpdateView(LoginRequiredMixin, UpdateView):
    model = Hearing
    form_class = HearingForm
    success_url = reverse_lazy('hearing:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_queryset(self):
        return self.request.user.hearings.all()


class HearingDeleteView(LoginRequiredMixin, DeleteView):
    model = Hearing
    success_url = reverse_lazy('hearing:list')

    def get_queryset(self):
        return self.request.user.hearings.all()
