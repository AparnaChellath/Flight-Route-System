from django.shortcuts import render
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView
from .models import AirportRoute
from .forms import AirportRouteForm, NthNodeSearchForm ,ShortestBetweenForm
from django.views import View
from django.views.generic import TemplateView
from .models import AirportRoute

class Home(TemplateView):
    template_name = 'home.html'


class AddAirportRouteView(CreateView):
    model = AirportRoute
    form_class = AirportRouteForm
    template_name = 'add_route.html'
    success_url = '/'


class NthNodeView(View):
    template_name = 'nth_node_search.html'

    def get(self, request):
        form = NthNodeSearchForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = NthNodeSearchForm(request.POST)
        result = None

        if form.is_valid():
            code = form.cleaned_data['airport_code']
            direction = form.cleaned_data['direction']
            n = form.cleaned_data['n']

            try:
                current = AirportRoute.objects.get(airport_code=code)
                new_position = current.position - n if direction == 'left' else current.position + n
                result = AirportRoute.objects.filter(position=new_position).first()
            except AirportRoute.DoesNotExist:
                result = None

        return render(request, self.template_name, {'form': form, 'result': result})


class LongestNodeView(TemplateView):
    template_name = 'longest_node.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['node'] = AirportRoute.objects.order_by('-duration').first()
        return context


class ShortestBetweenView(View):
    template_name = 'shortest_node.html'

    def get(self, request):
        form = ShortestBetweenForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = ShortestBetweenForm(request.POST)
        shortest = None

        if form.is_valid():
            airport1 = form.cleaned_data['airport1']
            airport2 = form.cleaned_data['airport2']

            try:
                pos1 = AirportRoute.objects.get(airport_code=airport1).position
                pos2 = AirportRoute.objects.get(airport_code=airport2).position

                low, high = sorted([pos1, pos2])
                in_between = AirportRoute.objects.filter(position__gt=low, position__lt=high)
                shortest = in_between.order_by('duration').first()
            except AirportRoute.DoesNotExist:
                shortest = None

        return render(request, self.template_name, {'form': form, 'shortest': shortest})
