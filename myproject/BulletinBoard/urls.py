from django.urls import path
from .views import PostsList, PostDetail, PostCreate, profile, MyPostsView, CreateResponseView, register, activate_account,resend_activation_code
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', PostsList.as_view(), name = 'post_list'),
    path('<int:pk>', PostDetail.as_view(), name = 'post_detail'),
    path('create/', PostCreate.as_view(), name='news_create'),
    path('profile/', profile, name='profile'),
    path('my-posts/', MyPostsView.as_view(), name='my_posts'),
    path('post/<int:post_id>/response/', CreateResponseView.as_view(), name='create_response'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(template_name='registration/logout.html',next_page='post_list'), name='logout'),
    path('accounts/register/', register, name='register'),
    path('accounts/activate/', activate_account, name='activate_account'),
    path('accounts/resend-code/', resend_activation_code, name='resend_activation_code'),
]