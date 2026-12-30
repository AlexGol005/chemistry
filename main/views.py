from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView

from .forms import AttestationJForm
from .models import AttestationJ, ResultValueJ


class Intro(View):
    """выводит страницу заставки"""
    def get(self, request):
        return render(request, 'main/intro.html')



class Contacts(View):
    """выводит страницу контакты"""
    def get(self, request):
        return render(request, 'main/contacts.html')


class IndexView(View):
    """выводит страницу главная страница по основному адресу "я химик"  """
    def get(self, request):
        # 1. Значение по умолчанию
        content_type = "nonchem"
        
        # 2. Логика определения типа
        if request.user.is_authenticated:
            # Проверяем атрибут userid у пользователя
            # Используем getattr на случай, если атрибута не существует
            if getattr(request.user.profile, 'userid', None) == "chem":
                content_type = "chem"
        
        # 3. Формируем контекст
        context = {
            'content_type': content_type,  # Передаем значение переменной
        }
        
        return render(request, 'main/main.html', context)




class EquipmentView(LoginRequiredMixin, TemplateView):
    """выводит страницу Инфраструктура лаборатории"""
    template_name = 'main/equipment.html'

    def get_context_data(self, **kwargs):
        context = super(EquipmentView, self).get_context_data(**kwargs)
        try:
            user = User.objects.get(username=self.request.user)
            if user.is_staff:
                context['USER'] = True
            if not user.is_staff:
                context['USER'] = False
        except:
            context['USER'] = False
        return context


# блок - демо

import random
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def demo_access_view(request):
    """Промежуточная страница с пояснением и авто-вход в демо-лабораторию без пароля"""
    if request.method == 'POST':
        demo_usernames = ['demo', 'demo2', 'demo3', 'demo4', 'demo6']
        demo_users = list(User.objects.filter(username__in=demo_usernames))

        if demo_users:
            demo_user = random.choice(demo_users)
            login(request, demo_user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(
                request,
                f'Вы вошли в тестовую лабораторию ({demo_user.profile.short_name}, права базового пользователя).'
            )
            return redirect(settings.LOGIN_REDIRECT_URL)
        else:
            messages.error(request, 'Тестовая учётная запись не найдена в базе данных.')
            return redirect('login')

    return render(request, 'main/demo_login.html')

from django.contrib.auth import logout
from django.shortcuts import redirect

def demo_exit_to_register(request):
    """Выходит из демо-аккаунта и сразу переводит на страницу регистрации"""
    logout(request)
    return redirect('heademployeereg')  # <-- укажите имя вашего URL регистрации (например, 'register' или 'signup')


