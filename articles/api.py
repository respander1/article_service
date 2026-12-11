import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .forms import ArticleForm
from .models import Article, reset_article_sequence


def json_response(data, status=200):
    response = JsonResponse(data, safe=False, status=status, json_dumps_params={'ensure_ascii': False})
    response['Content-Type'] = 'application/json; charset=utf-8'
    return response


@csrf_exempt
def articles_collection(request):
    if request.method == 'GET':
        data = [a.to_dict() for a in Article.objects.all()]
        return json_response(data)

    if request.method == 'POST':
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return json_response({'error': 'Некорректный JSON'}, status=400)

        form = ArticleForm(body)
        if form.is_valid():
            article = form.save()
            return json_response(article.to_dict(), status=201)
        return json_response({'errors': form.errors}, status=400)

    return json_response({'error': 'Метод не поддерживается'}, status=405)


@csrf_exempt
def article_detail(request, pk):
    try:
        article = Article.objects.get(pk=pk)
    except Article.DoesNotExist:
        return json_response({'error': 'Статья не найдена'}, status=404)

    if request.method == 'GET':
        return json_response(article.to_dict())

    if request.method == 'PUT':
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return json_response({'error': 'Некорректный JSON'}, status=400)

        form = ArticleForm(body, instance=article)
        if form.is_valid():
            article = form.save()
            return json_response(article.to_dict())
        return json_response({'errors': form.errors}, status=400)

    if request.method == 'DELETE':
        article.delete()
        reset_article_sequence()
        return json_response({'status': 'deleted'})

    return json_response({'error': 'Метод не поддерживается'}, status=405)
