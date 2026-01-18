from django.db.models.fields import return_None
from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
# from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
User = get_user_model()

from .models import Project, Agency, ProjectAuthorize, Location
from django.urls import reverse_lazy
from django.db.models import Sum

class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class ProjectListView(ListView):
    model = Project
    context_object_name = "projects"
    template_name = 'app/project_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '')
        if query:
            filtered_projects = Project.objects.filter(title__icontains=query).order_by('-date')
        else:
            filtered_projects = Project.objects.all()
        context['projects'] = filtered_projects
        context['total_projects'] = Project.objects.count()
        return context

    def post(self, request, *args, **kwargs):
        print(request.POST)
        return super().post(request, *args, **kwargs)


class ProjectDetailView(DetailView):
    model = Project
    context_object_name = "project"
    template_name = 'app/project_detail.html'

class ProjectCreateView(CreateView):
    model = Project
    fields = ['title', 'gov_agency', 'location', 'description', 'purpose', 'beneficiary'
              , 'budget', 'cost', 'date', 'status', 'authorizer', 'user']
    template_name = 'app/project_create.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['users'] = User.objects.all()
        context['locations'] = Location.objects.all()
        context['gov_agencys'] = Agency.objects.all()
        context['authorizers'] = ProjectAuthorize.objects.all()
        return context

class ProjectUpdateView(UpdateView):
    model = Project
    fields = ['title', 'gov_agency', 'location', 'description', 'purpose', 'beneficiary'
              , 'budget', 'cost', 'date', 'status', 'authorizer', 'user']
    template_name = 'app/project_update.html'

class ProjectDeleteView(DeleteView):
    model = Project
    template_name = 'app/project_delete.html'
    success_url = reverse_lazy('project')
