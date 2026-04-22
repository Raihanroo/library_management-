from rest_framework import serializers
from .models import Book
from django.db import IntegrityError

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'publication_year', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        extra_kwargs = {
            'isbn': {'error_messages': {'unique': 'এই ISBN নম্বর দিয়ে ইতিমধ্যে একটি বই আছে। অনুগ্রহ করে অন্য ISBN ব্যবহার করুন।'}}
        }

    def validate_isbn(self, value):
        """Validate ISBN length and uniqueness"""
        if not value:
            raise serializers.ValidationError("ISBN is required")
        if len(value) not in [10, 13]:
            raise serializers.ValidationError("ISBN must be 10 or 13 characters long")
        
        # Check if ISBN already exists (for create operation)
        if not self.instance:  # Creating new book
            if Book.objects.filter(isbn=value).exists():
                raise serializers.ValidationError(f"এই ISBN '{value}' ইতিমধ্যে ব্যবহৃত হয়েছে। অনুগ্রহ করে অন্য ISBN ব্যবহার করুন।")
        else:  # Updating existing book
            if Book.objects.filter(isbn=value).exclude(pk=self.instance.pk).exists():
                raise serializers.ValidationError(f"এই ISBN '{value}' ইতিমধ্যে ব্যবহৃত হয়েছে। অনুগ্রহ করে অন্য ISBN ব্যবহার করুন।")
        
        return value

    def validate_publication_year(self, value):
        """Validate publication year range"""
        if not value:
            raise serializers.ValidationError("Publication year is required")
        if value < 1000 or value > 2100:
            raise serializers.ValidationError("Please enter a valid publication year between 1000 and 2100")
        return value
    
    def validate_title(self, value):
        """Validate title is not empty"""
        if not value or not value.strip():
            raise serializers.ValidationError("Title cannot be empty")
        return value.strip()
    
    def validate_author(self, value):
        """Validate author is not empty"""
        if not value or not value.strip():
            raise serializers.ValidationError("Author cannot be empty")
        return value.strip()
