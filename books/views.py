from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Book
from .serializers import BookSerializer

# API ViewSet
class BookViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for performing CRUD operations on Book model.
    
    list: GET /api/books/ - সব বই দেখুন
    create: POST /api/books/ - নতুন বই যোগ করুন
    retrieve: GET /api/books/{id}/ - একটি বই দেখুন
    update: PUT /api/books/{id}/ - বই আপডেট করুন
    partial_update: PATCH /api/books/{id}/ - বই আংশিক আপডেট করুন
    destroy: DELETE /api/books/{id}/ - বই মুছে ফেলুন
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search books by title or author"""
        query = request.query_params.get('q', '')
        if query:
            books = Book.objects.filter(
                title__icontains=query
            ) | Book.objects.filter(
                author__icontains=query
            )
            serializer = self.get_serializer(books, many=True)
            return Response(serializer.data)
        return Response({'message': 'Please provide a search query'}, status=status.HTTP_400_BAD_REQUEST)


# Web Views
def book_list_view(request):
    """Display all books with search functionality"""
    search_query = request.GET.get('search', '')
    if search_query:
        books = Book.objects.filter(
            title__icontains=search_query
        ) | Book.objects.filter(
            author__icontains=search_query
        )
    else:
        books = Book.objects.all()
    
    context = {
        'books': books,
        'total_books': Book.objects.count(),
        'search_query': search_query
    }
    return render(request, 'books/index.html', context)


def book_detail_view(request, pk):
    """Display single book details"""
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})


def book_create_view(request):
    """Create a new book"""
    if request.method == 'POST':
        book = Book(
            title=request.POST.get('title'),
            author=request.POST.get('author'),
            isbn=request.POST.get('isbn'),
            publication_year=request.POST.get('publication_year'),
            description=request.POST.get('description', '')
        )
        book.save()
        messages.success(request, f'বই "{book.title}" সফলভাবে যোগ করা হয়েছে!')
        return redirect('book-list')
    
    return render(request, 'books/book_form.html')


def book_update_view(request, pk):
    """Update an existing book"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.isbn = request.POST.get('isbn')
        book.publication_year = request.POST.get('publication_year')
        book.description = request.POST.get('description', '')
        book.save()
        messages.success(request, f'বই "{book.title}" সফলভাবে আপডেট করা হয়েছে!')
        return redirect('book-detail', pk=book.pk)
    
    return render(request, 'books/book_form.html', {'book': book})


def book_delete_view(request, pk):
    """Delete a book"""
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        title = book.title
        book.delete()
        messages.success(request, f'বই "{title}" সফলভাবে মুছে ফেলা হয়েছে!')
        return redirect('book-list')
    
    return render(request, 'books/book_confirm_delete.html', {'book': book})
