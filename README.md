Клонируйте репозиторий и cd.

Создайте .env файл с содержимым:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=octagon_db
DB_USER=octagon
DB_PASSWORD=12345
```

Создать виртуальное окружение

```bash
python -m venv .venv
source .venv/bin/activate
```

Установить зависимости

```bash
pip install -r requirements.txt
```

Запустить PostgreSQL

```bash
sudo service postgresql start
```

Создайте пользователя:

```
CREATE USER octagon WITH PASSWORD '12345';
CREATE DATABASE octagon_db OWNER octagon;
GRANT ALL PRIVILEGES ON DATABASE octagon_db TO octagon;
```

Запустить API

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

Проверка сервиса

```
http://127.0.0.1:8000/health

