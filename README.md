# Проект «API для Yatube»

## 🛠 Использованные технологии
![Python](https://img.shields.io/badge/Python-3.12.4-blue)
![Django](https://img.shields.io/badge/Django-5.1.1-green)
![flake8](https://img.shields.io/badge/flake8-7.1.1-orange)
![Pytest](https://img.shields.io/badge/pytest-8.3.3-yellow)
![Postman](https://img.shields.io/badge/Postman-11.67.3-orange)
![Swagger](https://img.shields.io/badge/Swagger-5.0-green)

## 📌 Описание
API для Yatub, представляет собой проект социальной сети в которой реализованы следующие возможности:
- просамтривать, публиковать, редактировать, удалять записи,
- комментировать записи,
- просматривать и создавать группы,
- подписываться или отписываться от авторов.
К API есть документация по адресу http://localhost:8000/redoc/

## ⚙️ Как запустить проект:

Код | Описание
--- | ---
`cd api-final-yatube-main/` | Клонируем репозиторий и переходим в его директорию
`python -m venv env` \| `source env/bin/activate` | Cоздаём и активируем виртуальное окружение
`python -m pip install --upgrade pip` | Обновляем менеджер "pip"
`pip install -r requirements.txt` | Устанавливаем зависимости из файла requirements.txt
`python manage.py migrate` | Выполняем миграции
`python manage.py runserver` | Запускаем проект
`http://127.0.0.1:8000/redoc` | Переходим по ссылке, открывается документация по проекту

## 💡 Примеры работы с API для всех пользователей
Для неавторизованных пользователей работа с API доступна в режиме чтения, что-либо изменить или создать не получится.

Запрос | Ссылка | Описание
:---: | --- | ---
GET | `api/v1/posts/` | Получение списка всех публикаций.
GET | `api/v1/posts/{id}/` | Получение публикации по id
GET | `api/v1/groups/` | Получение списка доступных сообществ
GET | `api/v1/groups/{id}/` | Получение информации о сообществе по id
GET | `api/v1/{post_id}/comments/` | Получение всех комментариев к публикации
GET | `api/v1/{post_id}/comments/{id}/` | Получение комментария к публикации по id
При указании параметров limit и offset выдача должна работать с пагинацией.

## Автор
[Кравченко Антон](https://github.com/ni-paa)
