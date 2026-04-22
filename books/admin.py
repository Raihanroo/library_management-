from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'isbn', 'publication_year', 'created_at']
    list_filter = ['publication_year', 'created_at']
    search_fields = ['title', 'author', 'isbn']
    ordering = ['-created_at']
