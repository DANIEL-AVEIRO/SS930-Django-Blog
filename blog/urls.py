"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from app import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = (
    [
        path("admin/", admin.site.urls),
        path("", views.index, name="home"),
        # PWA
        path("", include("pwa.urls")),
        path("post/list/", views.post_list, name="post_list"),
        path("post/create/", views.post_create, name="post_create"),
        path("post/update/<uuid:pk>/", views.post_update, name="post_update"),
        path("post/delete/<uuid:pk>/", views.post_delete, name="post_delete"),
        path("post/details/<uuid:pk>/", views.post_details, name="post_details"),
        path("category/list/", views.category_list, name="category_list"),
        path("category/create/", views.category_create, name="category_create"),
        path(
            "category/update/<uuid:pk>/", views.category_update, name="category_update"
        ),
        path(
            "category/delete/<uuid:pk>/", views.category_delete, name="category_delete"
        ),
        path("register/", views.register, name="register"),
        path("login/", views.login_view, name="login"),
        path("logout/", views.logout_view, name="logout"),
        path(
            "comment/create/<uuid:post_pk>/",
            views.comment_create,
            name="comment_create",
        ),
        path("change-password/", views.change_password, name="change_password"),
    ]
    + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
)
