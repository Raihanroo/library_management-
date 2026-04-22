from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BookViewSet,
    book_list_view,
    book_detail_view,
    book_create_view,
    book_update_view,
    book_delete_view
)

# API Router
router = DefaultRouter()
router.register(r'books', BookViewSet, basename='api-book')

# URL Patterns
urlpatterns = [
    # API URLs
    path('api/', include(router.urls)),
    
    # Web UI URLs
    path('', book_list_view, name='book-list'),
    path('book/<int:pk>/', book_detail_view, name='book-detail'),
    path('book/create/', book_create_view, name='book-create'),
    path('book/<int:pk>/update/', book_update_view, name='book-update'),
    path('book/<int:pk>/delete/', book_delete_view, name='book-delete'),
]
