from django.urls import path
from . import views

urlpatterns = [
    path("", views.book_list),
    path("create", views.book_create),
    path("books/<int:id>", views.book_details),
    path("books/<int:id>/edit", views.book_update),
    path("books/<int:id>/delete", views.delete_book),
    path("character/create", views.CharacterCreateView.as_view()),
    path("character", views.CharacterListView.as_view()),
    path('character/<int:id>/', views.CharacterDetailView.as_view()),
    path('character/<int:id>/edit', views.CharacterUpdateView.as_view()),
    path('character/<int:id>/delete', views.CharacterDeleteView.as_view()),
    path('auth/sign-up/', views.SignUpView.as_view()),



    
    
]
