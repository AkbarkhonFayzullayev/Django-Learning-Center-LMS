from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from .models import Subject
from .forms import SubjectForm


class SubjectCreateView(CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('core:home')


class SubjectUpdateView(UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('core:home')


class SubjectDeleteView(DeleteView):
    model = Subject
    template_name = 'academics/subject_delete.html'
    success_url = reverse_lazy('core:home')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = 'subject'
        return context