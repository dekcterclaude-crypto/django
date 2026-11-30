from django.shortcuts import render, redirect, get_object_or_404
from tour.forms import TourForm
from tour.models import Tour
from django.http import HttpResponse
from django.core.paginator import Paginator


# CRUD - Create, Read, Update, Delete

# Создание тура
def create_tour_view(request):
    if request.method == "POST":
        form = TourForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/tour_list/')
    else:
        form = TourForm()

    return render(request, 'tour/create_tour.html', {'form': form})


# Список туров с пагинацией
def read_tour_view(request):
    tours = Tour.objects.all().order_by("-id")

    paginator_tour = Paginator(tours, 2)
    page = request.GET.get('page')
    page_obj = paginator_tour.get_page(page)

    return render(request, 'tour/tour_list.html', {'car_list': page_obj})


# Изменение тура
def update_tour_view(request, id):
    tour_id = get_object_or_404(Tour, id=id)

    if request.method == "POST":
        form = TourForm(request.POST, instance=tour_id)
        if form.is_valid():
            form.save()
            return redirect('/tour_list/')
    else:
        form = TourForm(instance=tour_id)

    return render(request, 'tour/update_tour.html', {
        'form': form,
        'tour_id': tour_id
    })


# Удаление тура
def delete_tour_view(request, id):
    tour_id = get_object_or_404(Tour, id=id)
    tour_id.delete()

    return HttpResponse(
        '<h1>Вы успешно удалили тур! '
        '<a href="/tour_list/">Вернуться к списку туров</a></h1>'
    )
