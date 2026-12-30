from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import Post, Comment


# Temporary user for this learning practical
def get_demo_user():
    user = User.objects.first()

    if user is None:
        user = User.objects.create_user(
            username="student",
            password="student123"
        )

    return user


def post_list(request):
    posts = Post.objects.all().order_by('-created_at')

    return render(
        request,
        "post_list.html",
        {"posts": posts}
    )


def post_create(request):
    if request.method == "POST":
        Post.objects.create(
            user=get_demo_user(),
            caption=request.POST.get("caption"),
            image=request.FILES.get("image")
        )

        return redirect("post_list")

    return render(request, "post_form.html")


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)

    return render(
        request,
        "post_detail.html",
        {"post": post}
    )


def add_comment(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == "POST":
        Comment.objects.create(
            post=post,
            user=get_demo_user(),
            text=request.POST.get("text")
        )

        return redirect("post_detail", id=id)

    return render(
        request,
        "comment_form.html",
        {"post": post}
    )


def like_post(request, id):
    post = get_object_or_404(Post, id=id)
    user = get_demo_user()

    if post.likes.filter(id=user.id).exists():
        post.likes.remove(user)
    else:
        post.likes.add(user)

    return redirect("post_list")