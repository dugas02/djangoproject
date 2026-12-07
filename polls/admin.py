from django.contrib import admin

from .models import Question, Choice

# Registering the Question and Choice models with the admin site.      

admin.site.register(Question)