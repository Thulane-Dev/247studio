from django.shortcuts import render
from datetime import datetime

from django.http import HttpResponse
from django.template import loader

# ============= IndexView =============


def IndexView(request):
    current_year = datetime.now().year

    context = {
        "current_year": current_year,
        "show_navbar": False,
        "page": 'client/index.html',
    }

    if request.htmx:
        return render(request, 'client/index.html', context)
    return render(request, "client/base.html", context)


# ============= Sitemap View =============
def SitemapView(request):
    current_date = datetime.now().strftime('%Y-%m-%d')

    sitemap_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://www.247studio.co.za/</loc>
    <lastmod>{current_date}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>'''

    return HttpResponse(sitemap_content, content_type='application/xml')
