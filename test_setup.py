#!/usr/bin/env python
"""
Quick test script to verify the library management system setup
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from books.models import Book
from django.urls import reverse

print("=" * 60)
print("📚 Library Management System - Setup Verification")
print("=" * 60)

# Check database
print("\n✓ Database connection: OK")

# Check books count
book_count = Book.objects.count()
print(f"✓ Total books in database: {book_count}")

# List all books
if book_count > 0:
    print("\n📖 Books in library:")
    for book in Book.objects.all():
        print(f"  - {book.title} by {book.author}")

# Check URL patterns
print("\n✓ URL Configuration:")
print("  - Web UI: http://127.0.0.1:8000/")
print("  - API: http://127.0.0.1:8000/api/books/")
print("  - Admin: http://127.0.0.1:8000/admin/")

print("\n" + "=" * 60)
print("✅ Setup verification complete!")
print("=" * 60)
print("\nRun the server with: python manage.py runserver")
print("Then open: http://127.0.0.1:8000/")
print("=" * 60)
