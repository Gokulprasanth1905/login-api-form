from django.shortcuts import redirect


class AuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        open_paths = [
            '/',
            '/login/',
            '/register/',
            '/api/login/',
            '/api/register/',
            '/api/reset-password/',
        ]

        if request.path not in open_paths:
            if not request.session.get("username"):
                return redirect('/login/')

        return self.get_response(request)
