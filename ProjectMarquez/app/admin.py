from django.contrib import admin
from .models import Project, ProjectAuthorize, Agency, Location

admin.site.register(Project)
admin.site.register(ProjectAuthorize)
admin.site.register(Agency)
admin.site.register(Location)


