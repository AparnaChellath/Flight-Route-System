"""
URL configuration for Route_Project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from RouteApp.views import AddAirportRouteView,Home ,NthNodeView,LongestNodeView,ShortestBetweenView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',Home.as_view(),name='home_view'),
    path('add/', AddAirportRouteView.as_view(), name='add_route'),
    path('search-nth-node/', NthNodeView.as_view(), name='search_nth_node'),
    path('longest-node/', LongestNodeView.as_view(), name='longest_node'),
    path('shortest-between/', ShortestBetweenView.as_view(), name='shortest_between')
]+ static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
