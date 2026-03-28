from django.shortcuts import render

# Create your views here.
def homeView(request):
    return render(
        request,
        template_name="index.html",
        context={}
    )
def aboutView(request):
    return render(
        request,
        template_name="about.html",
        context={}
    )
def contactView(request):
    return render(
        request,
        template_name="contact.html",
        context={}
    )
def postView(request):
    return render(
        request,
        template_name="post.html",
        context={}
    )
