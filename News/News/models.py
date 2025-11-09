from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class News(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="news")
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="news_images/")
    content = models.TextField()
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title
