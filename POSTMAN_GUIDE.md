# 📮 Postman Testing Guide

## ✅ API is Working!

All API endpoints tested successfully. If you're getting 500 error, follow this guide.

## 🔧 Common Issues & Solutions

### Issue 1: CSRF Token Error (Most Common)

**Problem:** POST/PUT/PATCH/DELETE requests fail with 403 or 500 error

**Solution:** DRF doesn't need CSRF for API requests. Make sure:

1. **Use correct Content-Type header:**
   ```
   Content-Type: application/json
   ```

2. **Send JSON in request body** (not form-data)

### Issue 2: Server Not Running

**Problem:** Connection refused or timeout

**Solution:**
```bash
cd library_management
python manage.py runserver
```

Make sure server is running on: `http://127.0.0.1:8000`

## 📋 Postman Setup - Step by Step

### 1️⃣ GET All Books

**Method:** GET  
**URL:** `http://127.0.0.1:8000/api/books/`  
**Headers:** None needed  
**Body:** None

**Expected Response (200 OK):**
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

### 2️⃣ Create New Book (POST)

**Method:** POST  
**URL:** `http://127.0.0.1:8000/api/books/`  

**Headers:**
```
Content-Type: application/json
```

**Body (raw JSON):**
```json
{
  "title": "গীতাঞ্জলি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "9876543210",
  "publication_year": 1910,
  "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ"
}
```

**Expected Response (201 Created):**
```json
{
  "id": 3,
  "title": "গীতাঞ্জলি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "9876543210",
  "publication_year": 1910,
  "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ",
  "created_at": "2024-01-15T11:00:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

### 3️⃣ Get Single Book

**Method:** GET  
**URL:** `http://127.0.0.1:8000/api/books/1/`  
**Headers:** None needed  
**Body:** None

### 4️⃣ Update Book (PUT - Full Update)

**Method:** PUT  
**URL:** `http://127.0.0.1:8000/api/books/1/`  

**Headers:**
```
Content-Type: application/json
```

**Body (raw JSON):** All fields required
```json
{
  "title": "পথের পাঁচালী (নতুন সংস্করণ)",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "Updated description"
}
```

### 5️⃣ Partial Update (PATCH)

**Method:** PATCH  
**URL:** `http://127.0.0.1:8000/api/books/1/`  

**Headers:**
```
Content-Type: application/json
```

**Body (raw JSON):** Only fields to update
```json
{
  "description": "শুধু বিবরণ আপডেট"
}
```

### 6️⃣ Delete Book

**Method:** DELETE  
**URL:** `http://127.0.0.1:8000/api/books/1/`  
**Headers:** None needed  
**Body:** None

**Expected Response:** 204 No Content

### 7️⃣ Search Books

**Method:** GET  
**URL:** `http://127.0.0.1:8000/api/books/search/?q=পথের`  
**Headers:** None needed  
**Body:** None

## 🐛 Debugging 500 Errors

### Step 1: Check Server Logs

When you run `python manage.py runserver`, watch the terminal for error messages.

### Step 2: Enable Debug Mode

In `library_project/settings.py`, make sure:
```python
DEBUG = True
```

### Step 3: Check Request Format

**❌ Wrong (will cause error):**
- Body type: form-data
- Body type: x-www-form-urlencoded

**✅ Correct:**
- Body type: raw
- Format: JSON
- Header: Content-Type: application/json

### Step 4: Validate JSON

Make sure your JSON is valid:
```json
{
  "title": "Valid JSON",
  "author": "Test"
}
```

**Common JSON errors:**
- Missing quotes around keys
- Trailing commas
- Single quotes instead of double quotes

### Step 5: Check Field Requirements

**Required fields:**
- title (string)
- author (string)
- isbn (string, 10-13 characters)
- publication_year (integer, 1000-2100)

**Optional fields:**
- description (string)

## 📸 Postman Screenshots Setup

### For POST/PUT/PATCH requests:

1. Select method (POST/PUT/PATCH)
2. Enter URL
3. Go to "Headers" tab
4. Add: `Content-Type: application/json`
5. Go to "Body" tab
6. Select "raw"
7. Select "JSON" from dropdown
8. Paste JSON data
9. Click "Send"

## 🧪 Test with cURL (Alternative)

If Postman still has issues, test with cURL:

```bash
# GET all books
curl http://127.0.0.1:8000/api/books/

# POST new book
curl -X POST http://127.0.0.1:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Book",
    "author": "Test Author",
    "isbn": "1234567890",
    "publication_year": 2024
  }'

# PATCH update
curl -X PATCH http://127.0.0.1:8000/api/books/1/ \
  -H "Content-Type: application/json" \
  -d '{"description": "Updated"}'

# DELETE
curl -X DELETE http://127.0.0.1:8000/api/books/1/
```

## 🔍 Common Error Codes

- **200 OK** - Success (GET, PUT, PATCH)
- **201 Created** - Success (POST)
- **204 No Content** - Success (DELETE)
- **400 Bad Request** - Invalid data (check JSON format)
- **404 Not Found** - Book ID doesn't exist
- **500 Internal Server Error** - Server issue (check logs)

## 💡 Pro Tips

1. **Use Postman Collections** - Save all requests in a collection
2. **Use Variables** - Set `{{base_url}}` = `http://127.0.0.1:8000`
3. **Check Response** - Always check status code and response body
4. **Watch Server Logs** - Keep terminal visible while testing
5. **Test in Browser** - Visit `http://127.0.0.1:8000/api/books/` in browser first

## 🆘 Still Getting 500 Error?

Run this diagnostic:

```bash
cd library_management
python test_api.py
```

This will test all endpoints and show exactly where the error is.

If test_api.py works but Postman doesn't, the issue is with Postman configuration, not the API.

## 📞 Quick Checklist

- [ ] Server is running (`python manage.py runserver`)
- [ ] URL is correct (`http://127.0.0.1:8000/api/books/`)
- [ ] Method is correct (GET/POST/PUT/PATCH/DELETE)
- [ ] Content-Type header is set for POST/PUT/PATCH
- [ ] Body is "raw" and "JSON" format
- [ ] JSON is valid (no syntax errors)
- [ ] Required fields are included
- [ ] Server logs show no errors

---

**API is working perfectly!** If you follow this guide, Postman will work too. 🚀
