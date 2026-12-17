from django.shortcuts import render


def search(request):
    """Öğrenci sorgulama sayfasını gösterir."""
    context = {"message": "Öğrenci numarası giriniz."}
    return render(request, "students/search.html", context)
