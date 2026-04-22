#!/usr/bin/env python
"""
Debug server with detailed error logging
Run this to see exactly what's causing 500 errors
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from django.core.management import execute_from_command_line
from django.conf import settings

print("=" * 70)
print("🔍 DEBUG SERVER - Detailed Error Logging Enabled")
print("=" * 70)
print()
print("📊 Configuration:")
print(f"   DEBUG: {settings.DEBUG}")
print(f"   ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
print(f"   DATABASE: {settings.DATABASES['default']['ENGINE']}")
print()
print("🌐 Server will start on: http://127.0.0.1:8000")
print()
print("📋 Available Endpoints:")
print("   Web UI:  http://127.0.0.1:8000/")
print("   API:     http://127.0.0.1:8000/api/books/")
print("   Admin:   http://127.0.0.1:8000/admin/")
print()
print("🔍 Watching for errors... (Press Ctrl+C to stop)")
print("=" * 70)
print()

# Run server with verbose output
sys.argv = ['manage.py', 'runserver', '--verbosity', '2']
execute_from_command_line(sys.argv)
