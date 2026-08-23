from django.http import HttpResponse,JsonResponse
from django.shortcuts import render
from . import models
from django.core.paginator import Paginator
from django.db.models import Q
import markdown
# Create your views here.
def index(request):
    posts = models.Post.objects.all()
    page_number = request.GET.get('page')
    paginator = Paginator(posts,5)
    page_obj = paginator.get_page(page_number)
    return render(
        request,
        'blog/index.html',
        context={
            'page_obj':page_obj,
        }
    )

def detail(request,post_id):
    # 路径参数需要使用形参来传参
    post = models.Post.objects.get(id=post_id)
    # 只有通过创建md对象的方式才可以添加扩展package的字段 toc等
    md = markdown.Markdown(
        extensions=[
            'pymdownx.superfences',
            'tables',
            'codehilite',
            'toc',
            'footnotes', # 脚注，也是独立的html结构，但是会自动生成不需要想toc一样
            'pymdownx.tilde',
            'pymdownx.tasklist', # 允许前端出现任务列表——当然，这不包括与后端交互逻辑
        ])
    content_html = md.convert(post.content)
    toc_html = md.toc

    return render(
        request,
        'blog/detail.html',
        context={
            'post':post,
            'content_html':content_html,
            'toc_html':toc_html,
        }
    )

def category(request,category_id):
    category = models.Category.objects.get(id=category_id)

    posts = models.Post.objects.filter(category=category)

    return render(
        request,
        'blog/category.html',
        {
            "category":category,
            "posts":posts
        }
    )

def about(request):
    return render(request,'blog/about.html')

def search(request):
    print("hello i am search")
    query = request.GET.get('q')
    posts = models.Post.objects.filter(Q(title__icontains=query) |
                                       Q(content__icontains=query)
                                       ) if query else models.Post.objects.none()

    return render(
        request,
        'blog/search.html',
        {
            "posts":posts,
            "query":query,
        }
    )

def like_post(request,post_id):
    if request.method != 'POST':
        return JsonResponse({
            "error":"POST required"
        },
            status=400
        )
    post = models.Post.objects.get(id=post_id)
    post.likes = post.likes + 1
    post.save()

    return JsonResponse({
        'likes':post.likes
    })