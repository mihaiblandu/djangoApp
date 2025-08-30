# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('create/', views.create_post, name='create_post'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('edit/<slug:slug>/', views.edit_post, name='edit_post'),
    path('manage-comments/', views.manage_comments, name='manage_comments'),
    path('approve-comment/<int:comment_id>/', views.approve_comment, name='approve_comment'),
    path('delete-comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),
]