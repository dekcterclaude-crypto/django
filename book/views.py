from django.shortcuts import render ,get_object_or_404
from django.http import HttpResponse
from . import models
from datetime import datetime
from django.db.models import F

def search_view(request):
     query = request.GET.get('q', '')
     if query:
          book = models.Blog.objects.filter(title__icontains=query)
     else:
          return HttpResponse('Книга не найден!')
     return render(request, 'book_list.html', {'book': book})

def book_detail_view(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(models.Book, id=id)
        views_book = request.session.get('viewed_book', [])
        if id not in views_book:
             book_id.views = F('views') + 1
             book_id.save()
             book_id.refresh_from_db()
        views_book.append(id)
        request.session['viewed_book'] = views_book
    return render(request, 'book_detail.html', {'book_id': book_id})

def book_list_view(request):
    book = models.Book.objects.all()
    return render(request, 'book_list.html', {'book': book})


def image_django_view(request):
    return render(request, 'image_django.html')


def about_me_view(request):
    about_me = {
        "name": "Руслан",
        "work": "Официант",
        "hobby": "Чтение",
        "time": datetime.now(),
        "phone_numbers": ['0703648231', '0550789563']
    }
    return render(request, 'about_me.html', {'about_me': about_me})


def contacts(request):
    return render(request, 'contacts.html')
