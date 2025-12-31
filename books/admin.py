from django.contrib import admin
from .models import Book

# This allows the Admin to add/edit books via the Admin Panel
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'book_type', 'price')
    search_fields = ('name', 'author')
    list_filter = ('book_type',)