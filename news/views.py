from django.shortcuts import render
from django.http import HttpResponse
from .models import Article, Comment

# Create articles views.

def articles(request):
    rows = []
    for m in Article.objects.all():
        rows.append("Article: '{}' from {}".format(m.title,m.timestamp.strftime("%Y-%m-%d %H:%M:%S")))
        rows.append('text: {}'.format(m.text))
        rows += ['','-'*30,'']
        response = HttpResponse('\n'.join(rows))
        response['Content-Type'] = 'text/plain'
        return response