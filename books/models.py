from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name='বইয়ের নাম')
    author = models.CharField(max_length=100, verbose_name='লেখক')
    isbn = models.CharField(max_length=13, unique=True, verbose_name='ISBN')
    publication_year = models.IntegerField(verbose_name='প্রকাশ বছর')
    description = models.TextField(blank=True, null=True, verbose_name='বিবরণ')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'বই'
        verbose_name_plural = 'বই সমূহ'

    def __str__(self):
        return f"{self.title} - {self.author}"
