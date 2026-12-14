from django.db import connection
from django.http import HttpResponse
from django.utils.html import escape


def hello(request):
    name = request.GET.get("name", "monde")
    return HttpResponse(f"Bonjour {escape(name)}")


def search(request):
    q = request.GET.get("q", "")
    with connection.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS notes (title TEXT)")
        cur.execute("SELECT title FROM notes WHERE title = %s", [q])
        rows = cur.fetchall()
    return HttpResponse(escape(str(rows)))
