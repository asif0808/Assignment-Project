from django.shortcuts import render, redirect
from .models import User, Post
from .forms import LoginUser, PostForm

def login_view(request):
    if request.method == 'POST':
        form = LoginUser(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            try:
                user = User.objects.get(username=username,password=password)
                request.session['user_id'] = user.id
                return redirect('create_post')
            except User.DoesNotExist:
                return render(
                    request,'login.html',{'form': form, 'error': 'Invalid credentials'})
    else:
        form = LoginUser()
    return render(request, 'login.html', {'form': form})

def create_post(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = user
            post.save()
            return redirect('create_post')
    else:
        form = PostForm()
    return render(
        request,'create_post.html',{'form': form})
