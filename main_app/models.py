from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator



class Book(models.Model):
    book_name = models.CharField(max_length=80, null=True)
    is_best_seller = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.book_name}"

    class Meta:
        db_table = "book"
        
class Character(models.Model):
    name = models.CharField(max_length=80, null=True)
    
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="character_in_book")
    
    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'character'
        
    
