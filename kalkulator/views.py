from django.shortcuts import render


# Create your views here.
def home(request):
    result = 0
    if request.method == 'POST':
        print("wysłany")
        weight = int(request.POST['weight'])
        height = int(request.POST['height'])
        result = weight / (height / 100) ** 2
    return render(request, "calculator.html", {'result': result})
