from .models import Book, Character
from django import forms


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["book_name", "is_best_seller"]


class CharacterForm(forms.ModelForm):
    class Meta:
        model = Character
        fields = ["name", "book"]
        

