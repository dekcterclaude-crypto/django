from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.http import HttpResponse
from django.core.paginator import Paginator
from .forms import TourForm
from .models import Tour


def create_tour_view(request):
    if request.method == "POST":
        form = TourForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/tour_list/')
    else:
        form = TourForm()

    return render(request, 'tour/create_tour.html', {'form': form})


def tour_list_view(request):
    search_query = request.GET.get('search', '').strip()
    tours = Tour.objects.all().order_by('-id')

    if search_query:
        tours = tours.filter(
            Q(title__icontains=search_query) |
            Q(categories__name__icontains=search_query) |
            Q(leader__icontains=search_query)
        ).distinct()

    paginator_tour = Paginator(tours, 2)
    page = request.GET.get('page')
    page_obj = paginator_tour.get_page(page)

    return render(request, 'tour/tour_list.html', {
        'tour_list': page_obj,
        'search_query': search_query
    })


def tour_detail_view(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)

    return render(request, 'tour/tour_detail.html', {
        'tour': tour
    })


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


def delete_tour_view(request, id):
    tour_id = get_object_or_404(Tour, id=id)
    tour_id.delete()

    return HttpResponse(
        '<h1>Вы успешно удалили тур! '
        '<a href="/tour_list/">Вернуться к списку туров</a></h1>'
    )
