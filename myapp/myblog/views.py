from django.shortcuts import render # pyright: ignore[reportMissingModuleSource]
from django.http import HttpResponse # type: ignore
from django.shortcuts import get_object_or_404
# Create your views here.

# def home(request):
#     context = {
#         'name':'chibueze',
#         'posts':[
#             {'title':'i am late to the party'},
#             {'title':'Today is a good day'},
#             {'title':'I love django'},
#         ]
#     }
#     return render(request, 'blog/index.html', context)

#create your views here
from .models import Post

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/index.html', {'posts':posts})

def post_detail_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/index.html', {'post':post})