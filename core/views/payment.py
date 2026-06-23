from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import PaymentForm
from core.models import Payment


class PaymentListView(LoginRequiredMixin, ListView):
    model = Payment
    context_object_name = 'payments'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q, Sum
        from django.utils import timezone

        now = timezone.now()
        payment_stats = self.request.user.payments.aggregate(
            total_count=Count('id', distinct=True),
            total_amount=Sum('amount'),
            month_count=Count(
                'id',
                filter=Q(payment_date__year=now.year, payment_date__month=now.month),
                distinct=True,
            ),
            month_amount=Sum(
                'amount',
                filter=Q(payment_date__year=now.year, payment_date__month=now.month),
            ),
        )
        context.update(
            {
                'total_payments': payment_stats['total_count'] or 0,
                'payments_total_amount': payment_stats['total_amount'] or 0,
                'payments_month_count': payment_stats['month_count'] or 0,
                'payments_month_amount': payment_stats['month_amount'] or 0,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.payments.select_related('case', 'hearing').all()


class PaymentCreateView(LoginRequiredMixin, CreateView):
    model = Payment
    form_class = PaymentForm
    success_url = reverse_lazy('payment:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class PaymentUpdateView(LoginRequiredMixin, UpdateView):
    model = Payment
    form_class = PaymentForm
    success_url = reverse_lazy('payment:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_queryset(self):
        return self.request.user.payments.all()


class PaymentDeleteView(LoginRequiredMixin, DeleteView):
    model = Payment
    success_url = reverse_lazy('payment:list')

    def get_queryset(self):
        return self.request.user.payments.all()
