from django.urls import path
from .views import HomePageView, AboutPageView, ProjectListView, ProjectDetailView, ProjectCreateView, ProjectUpdateView, ProjectDeleteView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('blog/', ProjectListView.as_view(), name='project'),
    path('blog/<int:pk>', ProjectDetailView.as_view(), name='project_detail'),
    path('blog/create', ProjectCreateView.as_view(), name='project_create'),
    path('blog/<int:pk>/edit', ProjectUpdateView.as_view(), name='project_update'),
    path('blog/<int:pk>/delete', ProjectDeleteView.as_view(), name='project_delete'),

]

