
from django.urls import path
from .import views

urlpatterns = [
    path('', views.IndexView, name='index'),
    # ... your other URLs
    path('sitemap.xml', views.SitemapView, name='sitemap'),  # Add this line
]
