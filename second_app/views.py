from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (View, TemplateView, ListView, DetailView, UpdateView, DeleteView, CreateView)


# Create your views here.
class IndexView(TemplateView):
    template_name = 'second_app/index.html'


class SchoolListView(ListView):
    context_object_name = 'schools'
    model = models.School


class SchoolDetailView(DetailView):
    context_object_name = 'school_detail'
    model = models.School
    template_name = 'second_app/school_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['students'] = self.object.students.all()
        return context

class SchoolUpdateView(UpdateView):
    fields = ('name','location')
    model = models.School
    success_url = reverse_lazy('second_app:school_list')


class SchoolDeleteView(DeleteView):
    model = models.School
    success_url = reverse_lazy('second_app:school_list')

class SchoolCreateView(CreateView):
    fields = ('name','location')
    model = models.School
    success_url = reverse_lazy('second_app:school_list')

class StudentListView(ListView):
    context_object_name = 'students'
    model = models.Student
