## 📋 Описание проекта
Решение двух задач по работе с ORM Django:
1. **Миграции** - изменение связи с ForeignKey на ManyToMany
2. **Связь многие-ко-многим** с дополнительными полями

## 🎯 Выполненные задачи

### Задача 1: Миграции (Школа)
- ✅ Изменена связь между Student и Teacher с ForeignKey на ManyToManyField
- ✅ Добавлен `related_name='students'` для обратной связи
- ✅ Реализована оптимизация запросов с `prefetch_related`
- ✅ Обновлен интерфейс админки с `filter_horizontal`
- ✅ Созданы шаблоны для отображения учеников с учителями

### Задача 2: Связь многие-ко-многим (Статьи)
- ✅ Реализована связь Article-Tag через промежуточную модель Scope
- ✅ Добавлено поле `is_main` для основного раздела
- ✅ Реализована валидация одного основного раздела
- ✅ Настроена админка с inline-формами и валидацией

## 🚀 Быстрый старт

```bash
# Клонирование
git clone https://github.com/ВАШ_ЛОГИН/django_orm_task2.git
cd django_orm_task2

# Виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Зависимости
pip install -r requirements.txt

# Миграции
python manage.py migrate

# Тестовые данные
python manage.py loaddata school/fixtures/school.json
python manage.py loaddata articles/fixtures/articles_simple.json

# Суперпользователь
python manage.py createsuperuser

# Запуск
python manage.py runserver
