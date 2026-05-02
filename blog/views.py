from django.shortcuts import render, get_object_or_404
from .models import Post, Profile
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Post, Comment
from django.contrib.auth.decorators import login_required


def post_list(request):
    query = request.GET.get('q')

    if query:
        posts = Post.objects.filter(title__icontains=query) | Post.objects.filter(content__icontains=query)
    else:
        posts = Post.objects.all()

    return render(request, 'blog/post_list.html', {'posts': posts})


# def index(request):
#     posts = Post.objects.all().order_by('-id')  # latest first

#     context = {
#         'posts': posts
#     }

#     return render(request, 'blog/index.html', context)




def home(request):
    category = request.GET.get('category')   

    posts = Post.objects.all().order_by('-id')

    if category:
        posts = posts.filter(category=category)

    categories = ["All", "Tech", "AI", "Education", "News", "Sports", "Chess"]

    return render(request, 'blog/home.html', {
        'posts': posts,
        'categories': categories,
        'selected_category': category
    })
    
    
    
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'blog/login.html')


@login_required
def user_logout(request):
    logout(request)
    return redirect('login')



def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            messages.success(request, "Account created successfully")
            return redirect('login')

    return render(request, 'blog/register.html')



@login_required
def user_profile(request):
    posts = Post.objects.filter(author=request.user.username)
    return render(request, 'blog/profile.html', {'posts': posts})

@login_required
def edit_profile(request):
    user = request.user

    # ✅ create profile if not exists
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')

        # ✅ image upload
        if request.FILES.get('image'):
            profile.image = request.FILES.get('image')

        user.save()
        profile.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('user_profile')

    return render(request, 'blog/edit_profile.html')




@login_required
def add_post(request):
    categories = ["Tech", "AI", "Education", "News", "Sports", "Chess"]

    if request.method == "POST":
        Post.objects.create(
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            author=request.user.username,
            image=request.FILES.get('image'),
            category=request.POST.get('category')
        )
        return redirect('home')

    return render(request, 'blog/add_post.html', {'categories': categories})



@login_required
def edit_post(request, id):
    post = get_object_or_404(Post, id=id)


    if post.author != request.user.username:
        return redirect('home')

    if request.method == "POST":
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')

        # 📷 update image if new uploaded
        if request.FILES.get('image'):
            post.image = request.FILES['image']

        post.save()
        return redirect('post_detail', id=post.id)

    return render(request, 'blog/edit_post.html', {
        'post': post
    })
    
    
@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id)

   
    if post.author != request.user.username:
        return redirect('home')

   
    if request.method == "POST":
        post.delete()
        return redirect('log/user_profile')

    return render(request, 'blog/delete_post.html', {
        'post': post
    })
    
    
    
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all().order_by('-id')

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')   # 👈 NEW
        content = request.POST.get('content')

        Comment.objects.create(
            post=post,
            name=name,
            email=email,
            content=content
        )
        return redirect('post_detail', id=post.id)

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments
    })


