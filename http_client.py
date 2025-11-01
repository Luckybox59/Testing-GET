"""Модуль для выполнения HTTP GET-запросов с использованием requests."""
import requests


class HttpError(Exception):
    """Исключение, выбрасываемое при ошибках HTTP-запросов."""
    pass


def get(url: str, params: dict | None = None, timeout: int = 10):
    """
    Выполняет GET-запрос и возвращает JSON-объект или текст.

    Args:
        url: URL для запроса.
        params: Опциональные параметры запроса.
        timeout: Таймаут ожидания ответа в секундах.

    Returns:
        Распарсенный JSON (dict или list), если ответ содержит валидный JSON.
        В противном случае возвращает текстовое содержимое ответа.

    Raises:
        HttpError: В случае сетевой ошибки или если код ответа HTTP - 4xx или 5xx.
    """
    try:
        response = requests.get(
            url,
            params=params,
            timeout=timeout,
            headers={"User-Agent": "CLI-HTTP-Client/1.0"},
        )
        response.raise_for_status()
        try:
            return response.json()
        except requests.exceptions.JSONDecodeError:
            return response.text
    except requests.exceptions.RequestException as e:
        raise HttpError(f"Ошибка запроса: {e}") from e
