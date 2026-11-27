from django.shortcuts import render


def register_view(request):
    context = {
        'demo_notice': request.method == 'POST',
    }
    return render(request, 'store/auth/register.html', context)


def login_view(request):
    context = {
        'demo_notice': request.method == 'POST',
    }
    return render(request, 'store/auth/login.html', context)
