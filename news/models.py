from django.db import models

# Create a sample model for news articles and comments.
class Article(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField('Article text')
    timestamp = models.DateTimeField()

    def __str__(self):
        return self.title

class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    author = models.CharField(max_length=70)
    text = models.TextField('Comment text')

    def __str__(self):
        return '{}: {}'.format(self.author, self.text)
