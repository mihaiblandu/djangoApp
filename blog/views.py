# blog/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.utils.text import slugify
from .models import Post, Category, Comment
from accounts.decorators import author_or_above_required, editor_or_admin_required


def home(request):
    posts = Post.objects.filter(status='published').select_related('author', 'category')
    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'blog/home.html', {
        'page_obj': page_obj,
        'categories': categories
    })


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    comments = post.comments.filter(is_approved=True).select_related('author')

    if request.method == 'POST' and request.user.is_authenticated:
        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )
            messages.success(request, 'Comment added successfully! It will appear after approval.')
            return redirect('blog:post_detail', slug=slug)

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments
    })


@author_or_above_required
def create_post(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        status = request.POST.get('status', 'draft')

        if title and content:
            # Generate unique slug
            slug = slugify(title)
            original_slug = slug
            counter = 1
            while Post.objects.filter(slug=slug).exists():
                slug = f"{original_slug}-{counter}"
                counter += 1

            post = Post.objects.create(
                title=title,
                slug=slug,
                content=content,
                author=request.user,
                status=status
            )

            if category_id:
                try:
                    category = Category.objects.get(id=category_id)
                    post.category = category
                    post.save()
                except Category.DoesNotExist:
                    pass

            messages.success(request, 'Post created successfully!')
            return redirect('blog:my_posts')
        else:
            messages.error(request, 'Title and content are required.')

    return render(request, 'blog/create_post.html', {'categories': categories})


@author_or_above_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'blog/my_posts.html', {'posts': posts})


@author_or_above_required
def edit_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    # Check if user can edit this post
    if post.author != request.user and request.user.profile.role not in ['admin', 'editor']:
        messages.error(request, "You don't have permission to edit this post.")
        return redirect('blog:my_posts')

    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        status = request.POST.get('status')

        if title and content:
            post.title = title
            post.content = content
            post.status = status

            if category_id:
                try:
                    category = Category.objects.get(id=category_id)
                    post.category = category
                except Category.DoesNotExist:
                    post.category = None
            else:
                post.category = None

            post.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('blog:my_posts')
        else:
            messages.error(request, 'Title and content are required.')

    return render(request, 'blog/edit_post.html', {
        'post': post,
        'categories': categories
    })


@editor_or_admin_required
def manage_comments(request):
    comments = Comment.objects.all().select_related('author', 'post').order_by('-created_at')
    return render(request, 'blog/manage_comments.html', {'comments': comments})


@editor_or_admin_required
def approve_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    comment.is_approved = True
    comment.save()
    messages.success(request, 'Comment approved!')
    return redirect('blog:manage_comments')


@editor_or_admin_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    comment.delete()
    messages.success(request, 'Comment deleted!')
    return redirect('blog:manage_comments')