from django.shortcuts import render
from django.http import HttpResponse
from . import models, forms
from django.views import generic


class ReadListView(generic.ListView):
    template_name = 'parser/read_list.html'
    context_object_name = 'read'
    model = models.ReadModel

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')


class ReadFormView(generic.FormView):
    template_name = 'parser/read_form.html'
    form_class = forms.ParserForm

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            form.parser_data()
            return HttpResponse("STATUS 200....")
        else:
            return super(ReadFormView, self).post(request, *args, **kwargs)