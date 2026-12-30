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

def demo_access_view(request):
    """Страница и автоматический вход в тестовую лабораторию под учёткой demo"""
    DEMO_USERNAME = 'demo'
    DEMO_PASSWORD = '4321demo4321'  # <-- впишите пароль от demo

    if request.method == 'POST':
        user = authenticate(request, username=DEMO_USERNAME, password=DEMO_PASSWORD)
        if user is not None:
            login(request, user)
            messages.success(request, 'Вы вошли в тестовую лабораторию (демо-режим базовый пользователь).')
            return redirect('profile')  # <-- замените 'home' на имя вашего главного URL после входа (например, 'measureequipmentall')
        else:
            messages.error(request, 'Не удалось выполнить демо-вход. Проверьте логин и пароль тестовой учётной записи.')

    context = {
        'demo_login': DEMO_USERNAME,
        'demo_password': DEMO_PASSWORD,
    }
    return render(request, 'main/demo_login.html', context)
