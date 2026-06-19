from django.db import models

# 1. Таблица Пользователей
class Customer(models.Model):
    login = models.CharField(max_length=50)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=30, default="Покупатель")

# 2. Категории блюд
class Category(models.Model):
    name = models.CharField(max_length=100)

# 3. Блюда (Меню)
class Menu(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=50, default="В наличии")

# 4. Заказы
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=50, default="Новый")
    created_at = models.DateTimeField(auto_now_add=True)

# 5. Содержимое заказов
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(Menu, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

# 6. Склад / Ингредиенты
class Stock(models.Model):
    ingredient = models.CharField(max_length=100)
    quantity = models.FloatField(default=0)

# 7. Бонусы клиентов
class Bonus(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)
    balance = models.IntegerField(default=0)

# 8. Отзывы
class Review(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.IntegerField(default=5)

# 9. Логи системы
class SystemLog(models.Model):
    action = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

# 10. Информация о филиалах
class BranchInfo(models.Model):
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)

# 11. Поставщики продуктов
class Supplier(models.Model):
    company_name = models.CharField(max_length=150)
    contact_phone = models.CharField(max_length=20)
