from django.shortcuts import render, redirect, get_object_or_404
from .models import Menu, Customer


# 1. Авторизация (Вход в систему)
def login_view(request):
    error = None
    if request.method == "POST":
        login_input = request.POST.get("login")
        password_input = request.POST.get("password")

        # Ищем пользователя в нашей таблице Customer
        try:
            customer = Customer.objects.get(login=login_input, password=password_input)
            # Сохраняем данные в сессию, чтобы Django помнил, кто вошел
            request.session['user_id'] = customer.id
            request.session['user_role'] = customer.role
            request.session['user_login'] = customer.login

            # Разделение прав: сотрудники идут в панель управления, клиенты — на витрину
            if customer.role in ['Администратор', 'Кассир']:
                return redirect('admin_panel')
            return redirect('menu_page')
        except Customer.DoesNotExist:
            error = "Неверный логин или пароль!"

    return render(request, 'login.html', {'error': error})


# 2. Выход из системы
def logout_view(request):
    request.session.flush()  # Полностью очищаем сессию
    return redirect('menu_page')


# 3. Красивая витрина для Пользователя (Покупателя)
def menu_view(request):
    dishes = Menu.objects.all().order_by('id')
    # Проверяем, авторизован ли кто-то сейчас через сессию
    user_login = request.session.get('user_login')
    user_role = request.session.get('user_role')

    return render(request, 'menu.html', {
        'dishes': dishes,
        'user_login': user_login,
        'user_role': user_role
    })


# 4. Закрытая панель управления для Кассира и Администратора
def admin_panel_view(request):
    # Проверка прав доступа: если не сотрудник, выкидываем на главную
    if request.session.get('user_role') not in ['Администратор', 'Кассир']:
        return redirect('login_page')

    dishes = Menu.objects.all().order_by('id')
    return render(request, 'admin_panel.html', {
        'dishes': dishes,
        'user_login': request.session.get('user_login'),
        'user_role': request.session.get('user_role')
    })


# 5. CRUD: Добавление (только для Администратора/Кассира)
def add_dish(request):
    if request.session.get('user_role') not in ['Администратор', 'Кассир']:
        return redirect('login_page')
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        if name and price:
            Menu.objects.create(name=name, price=price)
    return redirect('admin_panel')


# 6. CRUD: Редактирование (только для Администратора/Кассира)
def edit_dish(request, dish_id):
    if request.session.get('user_role') not in ['Администратор', 'Кассир']:
        return redirect('login_page')
    if request.method == "POST":
        dish = get_object_or_404(Menu, id=dish_id)
        new_price = request.POST.get("price")
        if new_price:
            dish.price = new_price
            dish.save()
    return redirect('admin_panel')


# 7. CRUD: Удаление (только для Администратора/Кассира)
def delete_dish(request, dish_id):
    if request.session.get('user_role') not in ['Администратор', 'Кассир']:
        return redirect('login_page')
    if request.method == "POST":
        dish = get_object_or_404(Menu, id=dish_id)
        dish.delete()
    return redirect('admin_panel')
