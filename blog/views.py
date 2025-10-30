from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Post, ArticleType


class PostListView(ListView):
    """View for listing published posts"""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        return Post.objects.filter(is_published=True).order_by('-published_at')


class PostDetailView(DetailView):
    """View for displaying a single post"""
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(is_published=True)


def home(request):
    """Home page view"""
    latest_posts = Post.objects.filter(is_published=True).order_by('-published_at')[:5]
    context = {
        'latest_posts': latest_posts,
        'article_types': ArticleType.choices,
    }
    return render(request, 'blog/home.html', context)
