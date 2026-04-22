# 📚 API Usage Examples

## Base URL
```
http://127.0.0.1:8000/api/
```

## 1. সব বই দেখুন (GET All Books)

### Request
```bash
curl http://127.0.0.1:8000/api/books/
```

### Response
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "পথের পাঁচালী",
      "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
      "isbn": "1234567890",
      "publication_year": 1929,
      "description": "বাংলা সাহিত্যের অমর উপন্যাস",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

## 2. নতুন বই যোগ করুন (POST Create Book)

### Request
```bash
curl -X POST http://127.0.0.1:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "গীতাঞ্জলি",
    "author": "রবীন্দ্রনাথ ঠাকুর",
    "isbn": "9876543210",
    "publication_year": 1910,
    "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ"
  }'
```

### Response
```json
{
  "id": 2,
  "title": "গীতাঞ্জলি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "9876543210",
  "publication_year": 1910,
  "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ",
  "created_at": "2024-01-15T11:00:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

## 3. একটি বই দেখুন (GET Single Book)

### Request
```bash
curl http://127.0.0.1:8000/api/books/1/
```

### Response
```json
{
  "id": 1,
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "বাংলা সাহিত্যের অমর উপন্যাস",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

## 4. বই সম্পূর্ণ আপডেট করুন (PUT Update Book)

### Request
```bash
curl -X PUT http://127.0.0.1:8000/api/books/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "পথের পাঁচালী (নতুন সংস্করণ)",
    "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
    "isbn": "1234567890",
    "publication_year": 1929,
    "description": "বাংলা সাহিত্যের অমর উপন্যাস - নতুন সংস্করণ"
  }'
```

## 5. বই আংশিক আপডেট করুন (PATCH Partial Update)

### Request
```bash
curl -X PATCH http://127.0.0.1:8000/api/books/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "description": "শুধু বিবরণ আপডেট করা হলো"
  }'
```

### Response
```json
{
  "id": 1,
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "শুধু বিবরণ আপডেট করা হলো",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T12:00:00Z"
}
```

## 6. বই মুছে ফেলুন (DELETE Book)

### Request
```bash
curl -X DELETE http://127.0.0.1:8000/api/books/1/
```

### Response
```
HTTP 204 No Content
```

## 7. বই খুঁজুন (Search Books)

### Request
```bash
curl "http://127.0.0.1:8000/api/books/search/?q=পথের"
```

### Response
```json
[
  {
    "id": 1,
    "title": "পথের পাঁচালী",
    "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
    "isbn": "1234567890",
    "publication_year": 1929,
    "description": "বাংলা সাহিত্যের অমর উপন্যাস",
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-15T10:30:00Z"
  }
]
```

## Python Requests Example

```python
import requests

BASE_URL = "http://127.0.0.1:8000/api/books/"

# Create a book
new_book = {
    "title": "শেষের কবিতা",
    "author": "রবীন্দ্রনাথ ঠাকুর",
    "isbn": "1122334455",
    "publication_year": 1929,
    "description": "রোমান্টিক উপন্যাস"
}
response = requests.post(BASE_URL, json=new_book)
print(response.json())

# Get all books
response = requests.get(BASE_URL)
print(response.json())

# Update a book
update_data = {"description": "Updated description"}
response = requests.patch(f"{BASE_URL}1/", json=update_data)
print(response.json())

# Delete a book
response = requests.delete(f"{BASE_URL}1/")
print(response.status_code)
```

## JavaScript Fetch Example

```javascript
const BASE_URL = 'http://127.0.0.1:8000/api/books/';

// Create a book
fetch(BASE_URL, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    title: 'চোখের বালি',
    author: 'রবীন্দ্রনাথ ঠাকুর',
    isbn: '5544332211',
    publication_year: 1903,
    description: 'সামাজিক উপন্যাস'
  })
})
.then(response => response.json())
.then(data => console.log(data));

// Get all books
fetch(BASE_URL)
  .then(response => response.json())
  .then(data => console.log(data));

// Update a book
fetch(`${BASE_URL}1/`, {
  method: 'PATCH',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    description: 'Updated from JavaScript'
  })
})
.then(response => response.json())
.then(data => console.log(data));

// Delete a book
fetch(`${BASE_URL}1/`, {
  method: 'DELETE'
})
.then(response => console.log(response.status));
```

## Error Responses

### 400 Bad Request
```json
{
  "isbn": ["ISBN must be 10 or 13 characters long"],
  "publication_year": ["Please enter a valid publication year"]
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```
