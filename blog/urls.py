from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('index/',views.index,name='index',),
    path('detail/<int:post_id>/',views.detail,name='detail',),
    path('category/<int:category_id>/',views.category,name='category',),
    path('about/',views.about,name='about'),
    path('search/',views.search,name='search'),
]