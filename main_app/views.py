from django.shortcuts import render, redirect
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .models import Book, Character
from .form import BookForm, CharacterForm


# Create your views here.

def book_list(request):
    books = Book.objects.all()
    return render(request, "book-list.html", {"books": books})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            Book = form.save()
            return redirect("/")

    form = BookForm()
    return render(request, "book_form.html", {"form": form})

def book_details(request, id):
    book = Book.objects.get(id=id)
    return render(request, "book_details.html", {"book": book})

def book_update(request, id):
    book = Book.objects.get(id=id)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save()
            return redirect("/")

    form = BookForm(instance=book)
    return render(request, "book_form.html", {"form": form})


def delete_book(request, id):
    book = Book.objects.get(id = id)
    book.delete()
    return redirect('/')


class CharacterCreateView(CreateView):
    model = Character
    template_name = 'character_form.html'
    form_class = CharacterForm
    success_url = '/'
    
    
class CharacterListView(ListView):
    model=Character
    template_name='character_list.html'
    context_object_name = 'character'
    
class CharacterDetailView(DetailView):
    model = Character
    template_name = 'character_details.html'
    context_object_name = 'character'
    pk_url_kwarg = 'id'
    
class CharacterUpdateView(UpdateView):
    model = Character
    template_name = 'character_form.html'
    form_class = CharacterForm
    success_url = "/character"
    pk_url_kwarg = 'id' #change the dynamic url in the urls.py

class CharacterDeleteView(DeleteView):
    model= Character
    success_url='/character'
    pk_url_kwarg='id'
    
from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home
