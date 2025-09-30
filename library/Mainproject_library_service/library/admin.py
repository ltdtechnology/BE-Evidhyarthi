from django.contrib import admin
from .models import LibraryCard, Book, BookIssue, BookReturn, BookRequest

admin.site.register(LibraryCard)
admin.site.register(Book)
admin.site.register(BookIssue)
admin.site.register(BookReturn)
admin.site.register(BookRequest)
