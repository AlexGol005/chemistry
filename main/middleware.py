from django.contrib import messages
from django.shortcuts import redirect

class DemoModeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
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
                return None

            # Дополнительная страховка по пути для выхода и демо-входа
            path = request.path.lower()
            if path.endswith('/exit/') or path.endswith('/logout/') or '/demo' in path:
                return None

            # 2. Разрешаем все выгрузки Excel (где в пути есть export_ или /xls)
            if 'export_' in path or '/xls' in path:
                return None

            # 3. Блокируем любые изменения данных (POST, PUT, PATCH, DELETE)
            if request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
                messages.warning(
                    request, 
                    'Действие недоступно: вы находитесь в демонстрационном режиме.'
                )
                return redirect(request.META.get('HTTP_REFERER', '/'))

        return None
