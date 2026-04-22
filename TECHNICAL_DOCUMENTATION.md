# 📚 Library Management System - Technical Documentation

## 🏗️ Project Architecture Overview

Ei project Django REST Framework (DRF) use kore ekta complete Library Management System. Ekhane dual interface ache:
1. **REST API** - Backend API for external applications
2. **Web UI** - Browser-based visual interface

---

## 📂 Project Structure

```
library_management/
├── manage.py                          # Django management script
├── db.sqlite3                         # SQLite database
├── library_project/                   # Main project configuration
│   ├── __init__.py
│   ├── settings.py                    # Project settings & configuration
│   ├── urls.py                        # Root URL routing
│   └── wsgi.py                        # WSGI server configuration
└── books/                             # Books application
    ├── models.py                      # Database models (Book)
    ├── serializers.py                 # DRF serializers for API
    ├── views.py                       # API ViewSet + Web views
    ├── urls.py                        # App-level URL routing
    ├── admin.py                       # Django admin configuration
    ├── apps.py                        # App configuration
    ├── migrations/                    # Database migrations
    └── templates/books/               # HTML templates for Web UI
        ├── base.html                  # Base template with CSS
        ├── index.html                 # Book list page
        ├── book_detail.html           # Single book view
        ├── book_form.html             # Add/Edit form
        └── book_confirm_delete.html   # Delete confirmation
```

---

## 🗄️ Database Model (models.py)

### Book Model

```python
class Book(models.Model):
    title = models.CharField(max_length=200)           # বইয়ের নাম
    author = models.CharField(max_length=100)          # লেখক
    isbn = models.CharField(max_length=13, unique=True) # ISBN (unique)
    publication_year = models.IntegerField()           # প্রকাশ বছর
    description = models.TextField(blank=True, null=True) # বিবরণ (optional)
    created_at = models.DateTimeField(auto_now_add=True) # Auto timestamp
    updated_at = models.DateTimeField(auto_now=True)     # Auto timestamp
```

**Key Points:**
- `isbn` field is **UNIQUE** - duplicate ISBN allowed na
- `created_at` automatically set hoy jakhon create hoy
- `updated_at` automatically update hoy jakhon modify hoy
- `description` optional field (blank=True, null=True)
- Default ordering: newest first (`-created_at`)

---

## 🔄 Serializer (serializers.py)

### BookSerializer

Serializer er kaj holo Python objects ke JSON e convert kora ebong vice versa.

```python
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'publication_year', 
                  'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
```

**Validation Methods:**

1. **validate_isbn()**
   - Check kore ISBN 10 or 13 characters kina
   - Check kore duplicate ISBN ache kina
   - Create time e: sob books check kore
   - Update time e: current book chara baki sob check kore

2. **validate_publication_year()**
   - Range check: 1000 to 2100
   - Invalid year hole error throw kore

3. **validate_title()** & **validate_author()**
   - Empty string check kore
   - Whitespace trim kore

**Read-Only Fields:**
- `id` - Database auto-generate kore
- `created_at` - Django auto-set kore
- `updated_at` - Django auto-update kore

Client ei fields pathate parbe na, shudhu response e pabe.

---

## 🎯 Views & API Endpoints (views.py)

### 1. BookViewSet (REST API)

DRF er `ModelViewSet` use kore automatic CRUD operations create hoy.

```python
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
```

**ModelViewSet automatically provide kore:**

#### a) LIST - GET /api/books/
```
Request: GET /api/books/
Response: {
  "count": 5,
  "next": null,
  "previous": null,
  "results": [...]
}
```

**Kaj ki hoy:**
1. `Book.objects.all()` - Database theke sob books fetch kore
2. Serializer diye Python objects ke JSON e convert kore
3. Pagination apply kore (10 items per page)
4. Response return kore

#### b) CREATE - POST /api/books/
```
Request: POST /api/books/
Body: {
  "title": "Book Name",
  "author": "Author Name",
  "isbn": "1234567890",
  "publication_year": 2024
}
```

**Kaj ki hoy:**
1. Request body theke JSON data receive kore
2. Serializer validation run kore:
   - ISBN length check
   - ISBN uniqueness check
   - Year range check
   - Title/Author empty check
3. Validation pass hole database e save kore
4. Auto-generated fields add kore (id, created_at, updated_at)
5. 201 Created response return kore

**Validation Fail hole:**
```json
{
  "isbn": ["এই ISBN '1234567890' ইতিমধ্যে ব্যবহৃত হয়েছে"]
}
```
400 Bad Request return kore

#### c) RETRIEVE - GET /api/books/{id}/
```
Request: GET /api/books/5/
Response: {
  "id": 5,
  "title": "...",
  ...
}
```

**Kaj ki hoy:**
1. URL theke book ID extract kore
2. `Book.objects.get(pk=5)` - Database theke specific book fetch kore
3. Book na paile 404 Not Found return kore
4. Paile serializer diye JSON e convert kore return kore

#### d) UPDATE - PUT /api/books/{id}/
```
Request: PUT /api/books/5/
Body: {
  "title": "Updated Title",
  "author": "Updated Author",
  "isbn": "1234567890",
  "publication_year": 2024,
  "description": "Updated"
}
```

**Kaj ki hoy:**
1. Book ID diye database theke book fetch kore
2. **All fields** required (full update)
3. Validation run kore
4. Database e update kore
5. `updated_at` automatically update hoy
6. 200 OK response return kore

#### e) PARTIAL UPDATE - PATCH /api/books/{id}/
```
Request: PATCH /api/books/5/
Body: {
  "description": "Only updating description"
}
```

**Kaj ki hoy:**
1. Book ID diye database theke book fetch kore
2. **Only provided fields** update hoy
3. Baki fields unchanged thake
4. Validation run kore (shudhu provided fields er jonno)
5. Database e update kore
6. 200 OK response return kore

**PUT vs PATCH:**
- PUT = Full replacement (all fields required)
- PATCH = Partial update (only changed fields)

#### f) DELETE - DELETE /api/books/{id}/
```
Request: DELETE /api/books/5/
Response: 204 No Content
```

**Kaj ki hoy:**
1. Book ID diye database theke book fetch kore
2. Book na paile 404 Not Found
3. Paile database theke permanently delete kore
4. 204 No Content response return kore (no body)

#### g) SEARCH - GET /api/books/search/?q=query

Custom action using `@action` decorator:

```python
@action(detail=False, methods=['get'])
def search(self, request):
    query = request.query_params.get('q', '')
    books = Book.objects.filter(
        title__icontains=query
    ) | Book.objects.filter(
        author__icontains=query
    )
    serializer = self.get_serializer(books, many=True)
    return Response(serializer.data)
```

**Kaj ki hoy:**
1. URL query parameter theke search term niye
2. Database e title OR author e search kore (case-insensitive)
3. Matching books return kore
4. Empty query hole error message return kore

---

### 2. Web Views (Browser UI)

#### a) book_list_view() - Home Page
```python
def book_list_view(request):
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
```

**Kaj ki hoy:**
1. GET request e search parameter check kore
2. Search thakle filter kore, na hole sob books fetch kore
3. Total count calculate kore
4. Template e context pass kore render kore

#### b) book_detail_view() - Single Book
```python
def book_detail_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})
```

**Kaj ki hoy:**
1. URL theke book ID (pk) niye
2. Database theke book fetch kore
3. Na paile automatic 404 page show kore
4. Paile detail template e render kore

#### c) book_create_view() - Add New Book
```python
def book_create_view(request):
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
```

**Kaj ki hoy:**
1. GET request hole: Empty form show kore
2. POST request hole:
   - Form data theke values extract kore
   - New Book object create kore
   - Database e save kore
   - Success message set kore
   - Home page e redirect kore

#### d) book_update_view() - Edit Book
```python
def book_update_view(request, pk):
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
```

**Kaj ki hoy:**
1. Book ID diye existing book fetch kore
2. GET request hole: Pre-filled form show kore
3. POST request hole:
   - Form data diye book update kore
   - Database e save kore
   - Success message set kore
   - Book detail page e redirect kore

#### e) book_delete_view() - Delete Book
```python
def book_delete_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    if request.method == 'POST':
        title = book.title
        book.delete()
        messages.success(request, f'বই "{title}" সফলভাবে মুছে ফেলা হয়েছে!')
        return redirect('book-list')
    
    return render(request, 'books/book_confirm_delete.html', {'book': book})
```

**Kaj ki hoy:**
1. Book ID diye book fetch kore
2. GET request hole: Confirmation page show kore
3. POST request hole:
   - Book title save kore (delete er age)
   - Database theke delete kore
   - Success message set kore
   - Home page e redirect kore

---

## 🛣️ URL Routing

### Root URLs (library_project/urls.py)
```python
urlpatterns = [
    path('admin/', admin.site.urls),      # Django admin
    path('', include('books.urls')),      # Books app URLs
]
```

### Books App URLs (books/urls.py)
```python
# API Router
router = DefaultRouter()
router.register(r'books', BookViewSet, basename='api-book')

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
```

**Router automatically create kore:**
- `/api/books/` → list + create
- `/api/books/{id}/` → retrieve + update + delete
- `/api/books/search/` → custom search action

---

## 🔄 Request-Response Flow

### Example: POST /api/books/ (Create Book)

```
1. Client Request
   ↓
   POST /api/books/
   Body: {"title": "Book", "author": "Author", "isbn": "1234567890", "publication_year": 2024}

2. Django URL Routing
   ↓
   library_project/urls.py → books/urls.py → BookViewSet

3. DRF ViewSet
   ↓
   BookViewSet.create() method called

4. Serializer Validation
   ↓
   BookSerializer.validate_isbn() → Check length & uniqueness
   BookSerializer.validate_publication_year() → Check range
   BookSerializer.validate_title() → Check not empty
   BookSerializer.validate_author() → Check not empty

5. Database Operation
   ↓
   If validation passes:
     - Book.objects.create() → Insert into database
     - Auto-generate: id, created_at, updated_at
   
   If validation fails:
     - Return 400 Bad Request with error messages

6. Response
   ↓
   Success (201 Created):
   {
     "id": 5,
     "title": "Book",
     "author": "Author",
     "isbn": "1234567890",
     "publication_year": 2024,
     "description": "",
     "created_at": "2024-01-15T10:30:00Z",
     "updated_at": "2024-01-15T10:30:00Z"
   }
   
   Error (400 Bad Request):
   {
     "isbn": ["এই ISBN '1234567890' ইতিমধ্যে ব্যবহৃত হয়েছে"]
   }
```

---

## 🔐 Data Validation Flow

### ISBN Validation Example

```python
def validate_isbn(self, value):
    # Step 1: Check if empty
    if not value:
        raise ValidationError("ISBN is required")
    
    # Step 2: Check length
    if len(value) not in [10, 13]:
        raise ValidationError("ISBN must be 10 or 13 characters")
    
    # Step 3: Check uniqueness
    if not self.instance:  # Creating new book
        if Book.objects.filter(isbn=value).exists():
            raise ValidationError(f"ISBN '{value}' already exists")
    else:  # Updating existing book
        if Book.objects.filter(isbn=value).exclude(pk=self.instance.pk).exists():
            raise ValidationError(f"ISBN '{value}' already exists")
    
    return value
```

**Flow:**
1. Empty check → Error if empty
2. Length check → Error if not 10 or 13
3. Uniqueness check:
   - Create: Check all books
   - Update: Check all books except current one
4. Return value if all checks pass

---

## 📊 Database Queries

### Common Queries Used:

1. **Get all books:**
   ```python
   Book.objects.all()
   # SQL: SELECT * FROM books_book ORDER BY created_at DESC
   ```

2. **Get single book:**
   ```python
   Book.objects.get(pk=5)
   # SQL: SELECT * FROM books_book WHERE id = 5
   ```

3. **Search books:**
   ```python
   Book.objects.filter(title__icontains='query')
   # SQL: SELECT * FROM books_book WHERE title LIKE '%query%'
   ```

4. **Check existence:**
   ```python
   Book.objects.filter(isbn='1234567890').exists()
   # SQL: SELECT 1 FROM books_book WHERE isbn = '1234567890' LIMIT 1
   ```

5. **Count books:**
   ```python
   Book.objects.count()
   # SQL: SELECT COUNT(*) FROM books_book
   ```

6. **Create book:**
   ```python
   Book.objects.create(title='...', author='...', ...)
   # SQL: INSERT INTO books_book (title, author, ...) VALUES (...)
   ```

7. **Update book:**
   ```python
   book.save()
   # SQL: UPDATE books_book SET title='...', updated_at='...' WHERE id=5
   ```

8. **Delete book:**
   ```python
   book.delete()
   # SQL: DELETE FROM books_book WHERE id = 5
   ```

---

## 🎨 Frontend Templates

### Template Inheritance

```
base.html (Master template)
  ├── index.html (Book list)
  ├── book_detail.html (Single book)
  ├── book_form.html (Add/Edit form)
  └── book_confirm_delete.html (Delete confirmation)
```

**base.html** contains:
- HTML structure
- CSS styling (gradient design)
- Header with title
- Flash messages display
- Content block for child templates

**Child templates** extend base and fill content block.

---

## 🔧 Settings Configuration

### Key Settings (library_project/settings.py)

```python
# Apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',      # DRF for API
    'corsheaders',         # CORS support
    'books',               # Our app
]

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# DRF Configuration
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    'DEFAULT_AUTHENTICATION_CLASSES': [],
    'DEFAULT_PERMISSION_CLASSES': [],
}

# CORS
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True
```

---

## 🚀 Complete API Flow Summary

### GET Request Flow:
```
Client → Django URLs → ViewSet.list() → Database Query → 
Serializer (Python to JSON) → Response
```

### POST Request Flow:
```
Client → Django URLs → ViewSet.create() → 
Serializer Validation → Database Insert → 
Serializer (Python to JSON) → Response (201 Created)
```

### PUT/PATCH Request Flow:
```
Client → Django URLs → ViewSet.update()/partial_update() → 
Fetch from Database → Serializer Validation → 
Database Update → Serializer (Python to JSON) → Response (200 OK)
```

### DELETE Request Flow:
```
Client → Django URLs → ViewSet.destroy() → 
Fetch from Database → Database Delete → Response (204 No Content)
```

---

## 📈 Error Handling

### HTTP Status Codes:

- **200 OK** - Successful GET, PUT, PATCH
- **201 Created** - Successful POST
- **204 No Content** - Successful DELETE
- **400 Bad Request** - Validation error
- **404 Not Found** - Book doesn't exist
- **500 Internal Server Error** - Server error (e.g., duplicate ISBN without proper handling)

### Validation Errors Return:
```json
{
  "field_name": ["Error message in Bangla/English"]
}
```

---

## 🎯 Key Takeaways

1. **ModelViewSet** automatically provides all CRUD operations
2. **Serializer** handles validation and data conversion
3. **unique=True** on ISBN prevents duplicates at database level
4. **auto_now_add** and **auto_now** automatically manage timestamps
5. **read_only_fields** prevent clients from setting certain fields
6. **Router** automatically generates URL patterns for ViewSet
7. **Web views** provide traditional Django template-based UI
8. **API views** provide RESTful JSON API for external clients

---

Ei documentation e apnar pura project er technical details explain kora hoyeche - models, serializers, views, URLs, validation, database queries, request-response flow sob kichu! 🚀
