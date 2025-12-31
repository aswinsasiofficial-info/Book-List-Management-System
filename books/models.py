from django.db import models

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('Fiction', 'Fiction'),
        ('Non-Fiction', 'Non-Fiction'),
        ('Sci-Fi', 'Sci-Fi'),
        ('Mystery', 'Mystery'),
        ('Biography', 'Biography'),
        ('Technology', 'Technology'),
    ]

    name = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    book_type = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name