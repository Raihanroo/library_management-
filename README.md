# 📚 লাইব্রেরি ম্যানেজমেন্ট সিস্টেম (Django REST Framework)

Django REST Framework (DRF) দিয়ে তৈরি সম্পূর্ণ CRUD API সহ লাইব্রেরি ম্যানেজমেন্ট সিস্টেম।

## ফিচার সমূহ

✅ Beautiful Web UI with gradient design
✅ RESTful API with DRF
✅ বই যোগ করুন (Create) - POST
✅ সব বই দেখুন (Read) - GET
✅ বই এডিট করুন (Update) - PUT/PATCH
✅ বই ডিলিট করুন (Delete) - DELETE
✅ Search functionality (Web + API)
✅ SQLite Database
✅ Django Admin Panel
✅ CORS enabled
✅ Pagination support
✅ Responsive design
✅ Bangla language support

## ইনস্টলেশন

1. প্রথমে Python ইনস্টল করুন (যদি না থাকে)

2. প্রয়োজনীয় প্যাকেজ ইনস্টল করুন:
```bash
cd library_management
pip install -r requirements.txt
```

3. Database migrate করুন:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. (Optional) Admin user তৈরি করুন:
```bash
python manage.py createsuperuser
```

## কিভাবে চালাবেন

1. Database migrate করুন:
```bash
cd library_management
python manage.py makemigrations
python manage.py migrate
```

2. (Optional) Admin user তৈরি করুন:
```bash
python manage.py createsuperuser
```

3. Development server চালু করুন:
```bash
python manage.py runserver
```

4. Browser এ খুলুন:
   - Web UI: http://127.0.0.1:8000/
   - API: http://127.0.0.1:8000/api/books/
   - Admin Panel: http://127.0.0.1:8000/admin/

## API Endpoints

### 📖 সব বই দেখুন (List All Books)
```
GET /api/books/
```

### ➕ নতুন বই যোগ করুন (Create Book)
```
POST /api/books/
Content-Type: application/json

{
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "বাংলা সাহিত্যের অমর উপন্যাস"
}
```

### 🔍 একটি বই দেখুন (Get Single Book)
```
GET /api/books/{id}/
```

### ✏️ বই আপডেট করুন (Update Book)
```
PUT /api/books/{id}/
Content-Type: application/json

{
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "Updated description"
}
```

### 📝 আংশিক আপডেট (Partial Update)
```
PATCH /api/books/{id}/
Content-Type: application/json

{
  "description": "শুধু বিবরণ আপডেট"
}
```

### 🗑️ বই মুছে ফেলুন (Delete Book)
```
DELETE /api/books/{id}/
```

### 🔎 বই খুঁজুন (Search Books)
```
GET /api/books/search/?q=পথের
```

## প্রজেক্ট স্ট্রাকচার

```
library_management/
├── manage.py                    # Django management script
├── requirements.txt             # প্রয়োজনীয় প্যাকেজ
├── README.md                   # এই ফাইল
├── library_project/            # Main project folder
│   ├── __init__.py
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
└── books/                      # Books app
    ├── __init__.py
    ├── models.py               # Book model
    ├── serializers.py          # DRF serializers
    ├── views.py                # API views
    ├── urls.py                 # App URLs
    ├── admin.py                # Admin configuration
    └── apps.py                 # App configuration
```

## Postman/cURL দিয়ে টেস্ট করুন

### নতুন বই যোগ করুন:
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

### সব বই দেখুন:
```bash
curl http://127.0.0.1:8000/api/books/
```

### একটি বই দেখুন:
```bash
curl http://127.0.0.1:8000/api/books/1/
```

### বই আপডেট করুন:
```bash
curl -X PATCH http://127.0.0.1:8000/api/books/1/ \
  -H "Content-Type: application/json" \
  -d '{"description": "Updated description"}'
```

### বই মুছে ফেলুন:
```bash
curl -X DELETE http://127.0.0.1:8000/api/books/1/
```

## Features

- ✅ Complete CRUD operations
- ✅ RESTful API design
- ✅ Data validation
- ✅ Search functionality
- ✅ Pagination
- ✅ CORS support for frontend integration
- ✅ Django Admin interface
- ✅ SQLite database (easily switchable to PostgreSQL/MySQL)

## Next Steps

- Frontend তৈরি করুন (React, Vue, or Angular)
- Authentication যোগ করুন (JWT/Token)
- More filtering options
- File upload for book covers
- User management
- Borrowing system
