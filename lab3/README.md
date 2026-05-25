Лабораторная работа №3

- модель `CartItem` (товар + количество в корзине);
- в карточке корзины в админке товары добавляются/удаляются инлайном;
- итоговая сумма и количество единиц;
- неактивные корзины выделены в списке админки и на сайте;
- навигация по дате создания (`date_hierarchy`).

Запуск

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8002


- Сайт: http://127.0.0.1:8002/
- Админка: http://127.0.0.1:8002/admin/ 

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)