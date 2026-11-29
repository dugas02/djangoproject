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
    text = models.TextField('Comment text')
    timestamp = models.DateTimeField()

    def __str__(self):
        return self.text
