# 🚀 Quick Start Guide

## ✅ Setup Complete!

Apnar library management system already setup hoyeche ebong ready to use!

## 🎯 Ekhon Ki Korben?

### 1️⃣ Server Run Korun

```bash
cd library_management
python manage.py runserver
```

### 2️⃣ Browser e Khulun

Server start howar por ei URLs e jaan:

#### 🌐 Web Interface (Main UI)
```
http://127.0.0.1:8000/
```
Ekhane apni:
- ✅ Sob boi dekhte parben
- ✅ Notun boi add korte parben
- ✅ Boi edit korte parben
- ✅ Boi delete korte parben
- ✅ Boi search korte parben

#### 🔗 REST API
```
http://127.0.0.1:8000/api/books/
```
DRF browsable API interface - API test korar jonno

#### ⚙️ Admin Panel
```
http://127.0.0.1:8000/admin/
```
Admin panel access korar jonno prothome superuser create korun:
```bash
python manage.py createsuperuser
```

## 📊 Current Status

✅ Database: Setup complete (SQLite)
✅ Migrations: Applied
✅ Test Data: 1 book already added
✅ Templates: All UI files ready
✅ API: REST endpoints configured
✅ Admin: Panel configured

## 🎨 Features

### Web UI Features:
- 📚 Beautiful gradient design
- 🔍 Search functionality
- ➕ Add new books
- ✏️ Edit existing books
- 🗑️ Delete books with confirmation
- 📊 Statistics dashboard
- 📱 Responsive design

### API Features:
- GET /api/books/ - List all books
- POST /api/books/ - Create new book
- GET /api/books/{id}/ - Get single book
- PUT /api/books/{id}/ - Update book
- PATCH /api/books/{id}/ - Partial update
- DELETE /api/books/{id}/ - Delete book
- GET /api/books/search/?q=query - Search books

## 🧪 Test Korun

### Web UI Test:
1. Server run korun: `python manage.py runserver`
2. Browser e jaan: http://127.0.0.1:8000/
3. "নতুন বই যোগ করুন" button e click korun
4. Form fill up kore submit korun
5. Book list e notun boi dekhun

### API Test (curl):
```bash
# Get all books
curl http://127.0.0.1:8000/api/books/

# Create a new book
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

## 🐛 Troubleshooting

### Server start hochhe na?
```bash
# Check for errors
python manage.py check

# Verify migrations
python manage.py showmigrations
```

### Port already in use?
```bash
# Use different port
python manage.py runserver 8080
```

### Database issue?
```bash
# Reset database (WARNING: deletes all data)
rm db.sqlite3
python manage.py migrate
```

## 📁 Project Structure

```
library_management/
├── manage.py                 # Django management
├── db.sqlite3               # Database (auto-created)
├── requirements.txt         # Dependencies
├── library_project/         # Main project
│   ├── settings.py         # Configuration
│   ├── urls.py             # URL routing
│   └── wsgi.py             # WSGI config
└── books/                   # Books app
    ├── models.py           # Book model
    ├── views.py            # Views (Web + API)
    ├── serializers.py      # DRF serializers
    ├── urls.py             # App URLs
    ├── admin.py            # Admin config
    └── templates/          # HTML templates
        └── books/
            ├── base.html
            ├── index.html
            ├── book_detail.html
            ├── book_form.html
            └── book_confirm_delete.html
```

## 🎓 Next Steps

1. ✅ Server run korun ebong UI explore korun
2. ✅ Admin panel e login korun (superuser create korar por)
3. ✅ API endpoints test korun
4. ✅ Notun books add korun
5. ✅ Search functionality try korun

## 💡 Tips

- **Bangla text support**: Sob field e Bangla text use korte parben
- **Validation**: ISBN 10/13 characters hote hobe
- **Search**: Title ba author name diye search korte parben
- **API**: Postman ba curl diye API test korte parben
- **Admin**: Admin panel e advanced features ache

## 📞 Need Help?

- README.md - Detailed documentation
- API_EXAMPLES.md - API usage examples
- test_setup.py - Run to verify setup

---

**Ready to go! 🚀**

Just run: `python manage.py runserver`
Then visit: http://127.0.0.1:8000/
