from django.shortcuts import render, redirect
from .models import UserGreeting


def index(request):
    error_message = None
    last_user = UserGreeting.objects.last()

    if request.method == 'POST':
        entered_name = request.POST.get('user_name', '').strip()

        if not entered_name:
            error_message = "Ошибка: поле имени не может быть пустым!"
        else:
            UserGreeting.objects.create(name=entered_name)
            return redirect('index')

    context = {
        'greeting_name': last_user.name if last_user else None,
        'error': error_message,
    }
    return render(request, 'greetings/index.html', context)
