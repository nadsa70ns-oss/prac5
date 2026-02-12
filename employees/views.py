from django.shortcuts import render

def get_employee(request):
    employees = [
        {'id': 1, 'name': 'أحمد المنصور', 'salary': 7500, 'email': 'ahmed@example.com', 'phone': '05511'},
        {'id': 2, 'name': 'سارة فهد', 'salary': 9000, 'email': 'sara@example.com', 'phone': '05522'},
        {'id': 3, 'name': 'فيصل خالد', 'salary': 4500, 'email': 'faisal@example.com', 'phone': '05533'},
    ]
    return render(request, 'employee.html', {'employees': employees})