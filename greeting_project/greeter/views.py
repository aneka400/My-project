from django.shortcuts import render, redirect
from .forms import NameForm
from .models import UserName


def index(request):
    """
    Главная страница: отображает форму и приветствие после отправки.
    """
    greeting = None
    form = NameForm()

    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            user_name = form.save()
            # Редирект на GET с параметром, чтобы избежать повторной отправки формы (PRG-паттерн)
            return redirect(f'/?name={user_name.pk}')
        # Если форма невалидна — остаёмся на странице с ошибками

    # GET-запрос: проверяем, есть ли pk только что сохранённого имени
    name_pk = request.GET.get('name')
    if name_pk:
        try:
            saved = UserName.objects.get(pk=name_pk)
            greeting = saved.name
        except UserName.DoesNotExist:
            pass

    return render(request, 'greeter/index.html', {
        'form': form,
        'greeting': greeting,
    })
