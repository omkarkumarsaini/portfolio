from django.contrib import admin

from .models import Message, Project, Skill

admin.site.register([Project, Skill, Message])
