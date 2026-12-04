from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404, HttpResponseRedirect
from django.template import RequestContext, loader
from .models import Article, Comment

# Create articles views function.

def articles(request):
    '''
    rows = []
    for m in Article.objects.all():
        rows.append("Article: '{}' from {}".format(m.title,m.timestamp.strftime("%Y-%m-%d %H:%M:%S")))
        rows.append('text: {}'.format(m.text))
        rows += ['','-'*30,'']
        response = HttpResponse('\n'.join(rows))
        response['Content-Type'] = 'text/plain'
        return response
    '''
    # use the template to render the articles list

    template = loader.get_template('news/articles.html')
    context = {'articles': Article.objects.all()}
    return HttpResponse(template.render(context))

# Implement the articles_detail view function.
def articles_detail(request, article_id):
    '''
    try:
        m = Article.objects.get(id = article_id)
    except Article.DoesNotExist:
        raise Http404

    rows = [
        "Title: '{}'".format(m.title,m.timestamp.strftime("%Y-%m-%d %H:%M:%S")),
        'Text: {}'.format(m.text),
        '', '-'*30,
        'Comments:','']
    rows += ['{}: {}'.format(c.author, c.text) for c in m.comment_set.all()]
    response = HttpResponse('\n'.join(rows))
    response['Content-Type'] = 'text/plain'
    return response
    
    template = loader.get_template('news/articles_detail.html')
    context = {'article': get_object_or_404(Article, id=article_id)}
    return HttpResponse(template.render(context))
    '''
    name = ''
    text = ''
    article = get_object_or_404(Article, id=article_id)
    if 'save_comment' in request.POST:
        name = request.POST.get('visitor_name', '')
        text = request.POST.get('comment_text', '')
        if name and text:
            comment = article.comment_set.create(author=name, text=text)
            comment.save()
            return HttpResponseRedirect('.')
    else:
        return render(request, 'news/articles_detail.html', context = {'article': article, 'error': 'Input your name and a comment','visitor_name':name, 'comment_text': text})
    return render(request, 'news/articles_detail.html', context = {'article': article})


   
