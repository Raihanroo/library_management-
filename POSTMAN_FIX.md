# 🔧 Postman 500 Error - FIXED!

## ❌ Problem Identified

Apni POST request e `created_at` ebong `updated_at` fields pathacchen. Ei fields **read-only** - Django automatically set kore.

## ✅ Correct JSON for POST Request

### ❌ Wrong (Your Current Request):
```json
{
  "id": 1,
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "বাংলা সাহিত্যের অমর উপন্যাস",
  "created_at": "2026-04-21T16:44:40.270105+06:00",
  "updated_at": "2026-04-21T16:47:39.982944+06:00"
}
```

### ✅ Correct (Remove id, created_at, updated_at):
```json
{
  "title": "পথের পাঁচালী",
  "author": "বিভূতিভূষণ বন্দ্যোপাধ্যায়",
  "isbn": "1234567890",
  "publication_year": 1929,
  "description": "বাংলা সাহিত্যের অমর উপন্যাস"
}
```

## 📋 Field Rules

### Required Fields (Must Include):
- `title` - বইয়ের নাম (string)
- `author` - লেখক (string)
- `isbn` - ISBN নম্বর (string, 10 or 13 characters)
- `publication_year` - প্রকাশ বছর (integer, 1000-2100)

### Optional Fields:
- `description` - বিবরণ (string, can be empty)

### Read-Only Fields (DO NOT SEND):
- `id` - Automatically generated
- `created_at` - Automatically set
- `updated_at` - Automatically set

## 🎯 Quick Fix for Postman

### Method: POST
### URL: `http://127.0.0.1:8000/api/books/`

### Headers:
```
Content-Type: application/json
```

### Body (raw JSON):
```json
{
  "title": "গীতাঞ্জলি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "9876543210",
  "publication_year": 1910,
  "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ"
}
```

### Expected Response (201 Created):
```json
{
  "id": 4,
  "title": "গীতাঞ্জলি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "9876543210",
  "publication_year": 1910,
  "description": "নোবেল পুরস্কার প্রাপ্ত কাব্যগ্রন্থ",
  "created_at": "2026-04-21T17:00:00+06:00",
  "updated_at": "2026-04-21T17:00:00+06:00"
}
```

## 📝 More Examples

### Example 1: Minimal Book
```json
{
  "title": "শেষের কবিতা",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "1122334455",
  "publication_year": 1929
}
```

### Example 2: With Description
```json
{
  "title": "চোখের বালি",
  "author": "রবীন্দ্রনাথ ঠাকুর",
  "isbn": "5544332211",
  "publication_year": 1903,
  "description": "সামাজিক উপন্যাস"
}
```

### Example 3: English Book
```json
{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "9780743273565",
  "publication_year": 1925,
  "description": "Classic American novel"
}
```

## 🔄 For UPDATE Requests

### PUT (Full Update) - All fields required:
```json
{
  "title": "Updated Title",
  "author": "Updated Author",
  "isbn": "1234567890",
  "publication_year": 2024,
  "description": "Updated description"
}
```

### PATCH (Partial Update) - Only fields to update:
```json
{
  "description": "শুধু বিবরণ আপডেট"
}
```

OR

```json
{
  "title": "শুধু নাম আপডেট"
}
```

## ⚠️ Common Mistakes

### ❌ Mistake 1: Including ID in POST
```json
{
  "id": 1,  // ❌ Remove this
  "title": "Book"
}
```

### ❌ Mistake 2: Including timestamps
```json
{
  "title": "Book",
  "created_at": "2024-01-01",  // ❌ Remove this
  "updated_at": "2024-01-01"   // ❌ Remove this
}
```

### ❌ Mistake 3: Wrong ISBN length
```json
{
  "title": "Book",
  "isbn": "123"  // ❌ Must be 10 or 13 characters
}
```

### ❌ Mistake 4: Invalid year
```json
{
  "title": "Book",
  "publication_year": 500  // ❌ Must be between 1000-2100
}
```

## ✅ Validation Rules

1. **ISBN**: Must be exactly 10 or 13 characters
2. **Publication Year**: Must be between 1000 and 2100
3. **Title**: Required, cannot be empty
4. **Author**: Required, cannot be empty

## 🧪 Test Your Request

Copy this exact JSON and try in Postman:

```json
{
  "title": "Test Book",
  "author": "Test Author",
  "isbn": "1234567890",
  "publication_year": 2024,
  "description": "This is a test book"
}
```

This should return **201 Created** with the new book data including auto-generated `id`, `created_at`, and `updated_at`.

---

**Problem Solved! 🎉**

Just remove `id`, `created_at`, and `updated_at` from your POST request body.
