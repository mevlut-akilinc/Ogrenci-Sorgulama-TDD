from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    """Öğrenci sorgulama sayfasını gösterir."""
    # Sadece boşluk girildiğinde de ilk açılıştaki mesajı gösterelim.
    student_no = request.GET.get("student_no", "").strip()
    student = find_student(STUDENTS, student_no)
    if student:
        message = "Öğrenci bulundu."
    elif student_no:
        message = "Öğrenci bulunamadı."
    else:
        message = "Öğrenci numarası giriniz."
    context = {"message": message, "student": student}
    return render(request, "students/search.html", context)
