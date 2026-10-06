from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView, UpdateView, DetailView
from .forms import StudentsForm
from .models import Students


class PromoteStudentView(LoginRequiredMixin, View):
    def post(self, request, student_id):
        student = get_object_or_404(Students, id=student_id)

        if not request.user.has_perm('students.can_promote_student'):
            return HttpResponseForbidden('У вас нет прав на перевод студента.')

        student.year = student.next_year()
        student.save()
        return redirect('student:student_list')


class StudentsCreateView(CreateView):
    model = Students
    form_class = StudentsForm
    template_name = 'students/students_form.html'
    success_url = reverse_lazy('students:students_list')


class StudentsUpdateView(UpdateView):
    model = Students
    form_class = StudentsForm
    context_object_name = 'students'
    template_name = 'students/students_form.html'
    success_url = reverse_lazy('students:students_list')


class StudentsListView(ListView):
    model = Students
    context_object_name = 'students'
    template_name = 'students/students_list.html'


class StudentsDetailView(DetailView):
    model = Students
    context_object_name = 'students'
    template_name = 'students/students_detail.html'
