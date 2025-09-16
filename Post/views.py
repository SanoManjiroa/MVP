from django.shortcuts import render

def post(request):
    return render(request, "basedir_post_app.html")
