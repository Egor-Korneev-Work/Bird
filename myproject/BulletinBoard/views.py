from django.shortcuts import render
from django.views.generic import ListView, DetailView, UpdateView, DeleteView, CreateView
from .models import Post, PostCategory, Category, Response
from .forms import PostForm, ResponseForm
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.utils import timezone
import random
# Create your views here.


class PostsList(ListView):
    # Указываем модель, объекты которой мы будем выводить
    model = Post
    # Поле, которое будет использоваться для сортировки объектов
    # Указываем имя шаблона, в котором будут все инструкции о том,
    # как именно пользователю должны быть показаны наши объекты
    template_name = 'post/post.html'
    # Это имя списка, в котором будут лежать все объекты.
    # Его надо указать, чтобы обратиться к списку объектов в html-шаблоне.
    context_object_name = 'posts'
    paginate_by = 10

class MyPostsView(ListView):
    model = Post
    template_name = 'post/my_posts.html'
    context_object_name = 'posts'
    paginate_by = 5

    def get_queryset(self):
        # Только объявления текущего пользователя
        return Post.objects.filter(author=self.request.user).order_by('-created_at')

class PostDetail(DetailView):
    # Модель всё та же, но мы хотим получать информацию по отдельному товару
    model = Post
    # Используем другой шаблон — product.html
    template_name = 'post/posts.html'
    # Название объекта, в котором будет выбранный пользователем продукт
    context_object_name = 'posts'

class PostCreate(CreateView):
    form_class = PostForm
    model = Post
    template_name = 'post/post_edit.html'
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user  # 👈 Присваиваем автора
        return super().form_valid(form)

def profile(request):
    return render(request, 'profile.html')

class CreateResponseView(CreateView):
    model = Response
    form_class = ResponseForm
    template_name = 'post/create_response.html'

    def form_valid(self, form):
        # Получаем пост по ID из URL
        post = self.get_post()
        form.instance.post = post
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_post(self):
        # Получаем post_id из URL-параметра
        return Post.objects.get(id=self.kwargs['post_id'])

    def get_success_url(self):
        # Перенаправляем на страницу поста, к которому откликнулись
        return self.object.post.get_absolute_url()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['post'] = self.get_post()  # 👈 Добавляем пост в контекст
        return context

