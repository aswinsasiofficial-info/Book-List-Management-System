from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Book
from .forms import BookForm

# 1. List View with Filter
def book_list(request):
    query = request.GET.get('q')
    category_filter = request.GET.get('category')
    
    books = Book.objects.all()

    # Filter logic
    if query:
        books = books.filter(
            Q(name__icontains=query) | Q(author__icontains=query)
        )
    
    if category_filter:
        books = books.filter(book_type=category_filter)

    categories = Book.CATEGORY_CHOICES
    
    context = {
        'books': books,
        'categories': categories,
    }
    return render(request, 'books/book_list.html', context)

# 2. Add Book View
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form, 'title': 'Add New Book'})

# 3. Edit/Update Book View
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form, 'title': 'Edit Book'})

# 4. Delete Book View
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'books/book_confirm_delete.html', {'book': book})