from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import PaymentForm
from core.models import Payment
class PaymentListView(LoginRequiredMixin, ListView):
    model = Payment
    context_object_name = 'payments'
    paginate_by = 25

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
