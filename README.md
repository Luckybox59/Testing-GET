# CLI утилита для GET-запросов

Простой CLI-инструмент для выполнения GET-запросов с тремя основными функциями:
1.  **GET по URL**: Выполняет произвольный GET-запрос к указанному URL.
2.  **Страна**: Получает подробную информацию о стране через [Restcountries API](https://restcountries.com/).
3.  **Случайная собака**: Показывает ссылку на случайное изображение собаки из [Dog CEO API](https://dog.ceo/dog-api/).

## Установка и запуск

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <URL репозитория>
    cd <папка проекта>
    ```

2.  **Создайте и активируйте виртуальное окружение:**
    ```bash
    # Для Windows
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    
    # Для macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Запустите скрипт:**
    ```bash
    python main.py
    ```
