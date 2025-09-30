from rest_framework import serializers
from .models import LibraryCard, Book, BookIssue, BookReturn, BookRequest

class LibraryCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibraryCard
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class BookIssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookIssue
        fields = '__all__'

class BookReturnSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookReturn
        fields = '__all__'

class BookRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookRequest
        fields = '__all__'
