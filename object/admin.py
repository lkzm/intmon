from django.contrib import admin
from .models import Project,System, Alarm, SysFunction

admin.site.register(Project)
admin.site.register(System)
admin.site.register(Alarm)
admin.site.register(SysFunction)
# Register your models here.
