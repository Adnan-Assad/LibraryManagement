from rest_framework import serializers
from library.models import Author, Book, Member, BorrowRecord

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'biography']

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer() 
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'category', 'is_available']

    def create(self, validated_data):
        author_data = validated_data.pop('author') 
        author, created = Author.objects.get_or_create(**author_data)
        book = Book.objects.create(author=author, **validated_data)
        return book

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ['id', 'name', 'email', 'membership_date']

class BorrowRecordSerializer(serializers.ModelSerializer):
    book = BookSerializer()
    member = MemberSerializer()
    class Meta:
        model = BorrowRecord
        fields = ['id', 'book', 'member', 'borrow_date', 'return_date']