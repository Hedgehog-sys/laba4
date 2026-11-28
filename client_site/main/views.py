import requests
from django.shortcuts import render

def api_women_list_view(request):
    api_url = "http://127.0.0.1:8000/api/v1/womenlist/"

    try:
        response = requests.get(api_url, timeout=3)
        if response.status_code == 200:
            data = response.json()
            error_message = None
        else:
            data = []
            error_message = f"Ошибка сервера: {response.status_code}"
    except requests.exceptions.RequestException:
        data = []
        error_message = "Не удалось подключиться к API. Сервер API выключен!"

    return render(request, 'api_list.html', {'women_list': data, 'error_message': error_message})
