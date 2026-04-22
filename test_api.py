#!/usr/bin/env python
"""
Test API endpoints like Postman
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from django.test import Client
import json

client = Client()

print("=" * 60)
print("🧪 Testing API Endpoints")
print("=" * 60)

# Test GET request
print("\n1️⃣ Testing GET /api/books/")
response = client.get('/api/books/')
print(f"   Status: {response.status_code}")
if response.status_code == 200:
    print("   ✅ GET request successful")
    data = response.json()
    print(f"   📊 Total books: {data['count']}")
else:
    print(f"   ❌ Error: {response.content}")

# Test POST request
print("\n2️⃣ Testing POST /api/books/")
new_book = {
    "title": "Test Book from Script",
    "author": "Test Author",
    "isbn": "1111111111",
    "publication_year": 2024,
    "description": "Test description"
}
response = client.post(
    '/api/books/',
    data=json.dumps(new_book),
    content_type='application/json'
)
print(f"   Status: {response.status_code}")
if response.status_code == 201:
    print("   ✅ POST request successful")
    data = response.json()
    print(f"   📖 Created book ID: {data['id']}")
    book_id = data['id']
    
    # Test GET single book
    print(f"\n3️⃣ Testing GET /api/books/{book_id}/")
    response = client.get(f'/api/books/{book_id}/')
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print("   ✅ GET single book successful")
    
    # Test PATCH request
    print(f"\n4️⃣ Testing PATCH /api/books/{book_id}/")
    update_data = {"description": "Updated description"}
    response = client.patch(
        f'/api/books/{book_id}/',
        data=json.dumps(update_data),
        content_type='application/json'
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print("   ✅ PATCH request successful")
    
    # Test DELETE request
    print(f"\n5️⃣ Testing DELETE /api/books/{book_id}/")
    response = client.delete(f'/api/books/{book_id}/')
    print(f"   Status: {response.status_code}")
    if response.status_code == 204:
        print("   ✅ DELETE request successful")
else:
    print(f"   ❌ Error: {response.content}")

print("\n" + "=" * 60)
print("✅ API Testing Complete")
print("=" * 60)
