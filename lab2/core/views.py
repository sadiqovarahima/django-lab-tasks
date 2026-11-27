from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>Ana səhifə</h1><p>Universitet Portalına xoş gəlmisiniz!</p>")


def about(request):
    return HttpResponse("<h1>Haqqımızda</h1><p>Bu səhifə universitet portalı və tədris layihəsi haqqında məlumat verir.</p>")


def contact(request):
    return HttpResponse("<h1>Əlaqə</h1><p>E-poçt: info@university-portal.edu.az</p>")