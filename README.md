# Блогикум. Финальный проект

Сайт для публикаций с регистрацией, профилями, изображениями и комментариями.
Автор может редактировать и удалять свои записи и комментарии. Отложенные
и скрытые посты видит их автор. На главной, в категории и в профиле
отображается до 10 публикаций на странице.

## Запуск в Windows

Из корня репозитория в PowerShell. Нужен Python 3.12. Если среда `venv` уже создана на этой версии,
начните с команды `migrate`.

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe blogicum/manage.py migrate
.\venv\Scripts\python.exe blogicum/manage.py runserver 8002
```

Сайт откроется по адресу http://127.0.0.1:8002/.
Регистрация доступна по `/auth/registration/`, админка — по `/admin/`.
Чтобы наполнить **пустую** базу примерами, запустите
`.\venv\Scripts\python.exe blogicum/manage.py loaddata db.json`.
Для доступа к админке создайте суперпользователя командой
`.\venv\Scripts\python.exe blogicum/manage.py createsuperuser`.
Письма сброса пароля сохраняются в `blogicum/sent_emails/`.

## Проверки

```powershell
.\venv\Scripts\python.exe -m pytest
.\venv\Scripts\python.exe -m flake8 blogicum
.\venv\Scripts\python.exe blogicum/manage.py check
.\venv\Scripts\python.exe blogicum/manage.py makemigrations --check --dry-run
```
