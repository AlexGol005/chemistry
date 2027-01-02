from django.contrib import messages
from django.shortcuts import redirect

class DemoModeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Проверяем, что авторизован именно демо-пользователь Test
        if request.user.is_authenticated and request.user.username == 'Test':
            
            # 1. Разрешаем вход, регистрацию и все варианты выхода
            allowed_exact_names = [
                'logout',
                'exit',
                'chemexit',
                'demo_exit_to_register',
                'demo_access',
            ]
            current_url_name = request.resolver_match.url_name if request.resolver_match else ''

            if current_url_name in allowed_exact_names:
                return self.get_response(request)

            # 2. Разрешаем все выгрузки Excel (где в пути есть export_ или /xls)
            path = request.path.lower()
            if 'export_' in path or '/xls' in path:
                return self.get_response(request)

            # 3. Блокируем любые изменения данных (POST, PUT, PATCH, DELETE)
            if request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
                messages.warning(
                    request, 
                    'Действие недоступно: вы находитесь в демонстрационном режиме.'
                )
                return redirect(request.META.get('HTTP_REFERER', '/'))

        return self.get_response(request)
