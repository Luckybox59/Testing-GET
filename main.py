"""
Основной модуль CLI-утилиты для выполнения GET-запросов.

Предоставляет пользователю меню для выбора одного из трех действий:
- Сделать GET-запрос по произвольному URL.
- Получить информацию о стране.
- Получить ссылку на случайное изображение собаки.

Использует библиотеку rich для форматирования вывода в консоли.
"""
import json
from urllib import parse

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from http_client import get, HttpError

console = Console()


def human_int(n) -> str:
    """
    Форматирует целое число, добавляя разделители для тысяч.

    Args:
        n: Число для форматирования.

    Returns:
        Отформатированная строка с пробелами в качестве разделителей.
    """
    try:
        return f"{int(n):,}".replace(",", " ")
    except (ValueError, TypeError):
        return str(n)


def handle_get_by_url():
    """
    Обрабатывает запрос на получение данных по произвольному URL.

    Запрашивает у пользователя URL и опциональные параметры,
    выполняет GET-запрос и выводит результат в форматированной панели.
    """
    url = console.input("[bold cyan]Введите URL: [/]").strip()
    if not url:
        console.print("[bold red]URL не должен быть пустым.[/]")
        return

    qs_raw = console.input(
        "[bold cyan]Параметры (?key=value), Enter — без параметров: [/]"
    ).strip()
    params = dict(parse.parse_qsl(qs_raw, keep_blank_values=True)) if qs_raw else None

    try:
        with console.status("[yellow]Выполняется запрос...[/]"):
            data = get(url, params=params, timeout=15)
    except HttpError as e:
        console.print(Panel(str(e), title="[bold red]Ошибка запроса[/]", border_style="red"))
        return

    if isinstance(data, (dict, list)):
        text = json.dumps(data, ensure_ascii=False, indent=2)
        console.print(
            Panel(text, title="[bold green]Ответ (JSON)[/]", border_style="green")
        )
    else:
        console.print(
            Panel(str(data), title="[bold green]Ответ (TEXT)[/]", border_style="green")
        )


def handle_country():
    """
    Обрабатывает запрос на получение информации о стране.

    Запрашивает у пользователя название страны, обращается к Restcountries API
    и выводит полученные данные в виде таблицы.
    """
    country_name = console.input("[bold cyan]Введите страну (на любом языке): [/]").strip()
    if not country_name:
        console.print("[bold red]Название страны не должно быть пустым.[/]")
        return

    url = f"https://restcountries.com/v3.1/name/{parse.quote(country_name)}"
    try:
        with console.status("[yellow]Ищем страну...[/]"):
            data = get(url, timeout=15)
    except HttpError as e:
        console.print(Panel(str(e), title="[bold red]Ошибка запроса[/]", border_style="red"))
        return

    if not isinstance(data, list) or not data:
        console.print(
            Panel(
                "Страна не найдена или API вернул пустой ответ.",
                title="[bold yellow]Не найдено[/]",
                border_style="yellow",
            )
        )
        return

    country = data[0]
    name = country.get("name", {})
    currencies = country.get("currencies", {})
    languages = country.get("languages", {})

    table = Table(
        title=f"[bold bright_magenta]Информация о стране: {name.get('common', 'N/A')}[/]",
        show_header=False,
    )
    table.add_column("Характеристика", style="cyan", no_wrap=True)
    table.add_column("Значение", style="magenta")

    table.add_row("Официальное название", name.get("official", "—"))
    table.add_row("Короткое название", name.get("common", "—"))
    table.add_row("Столица", ", ".join(country.get("capital", ["—"])))
    table.add_row("Регион", country.get("region", "—"))
    table.add_row("Субрегион", country.get("subregion", "—"))
    table.add_row("Население", human_int(country.get("population", 0)))
    table.add_row("Площадь", f"{human_int(country.get('area', 0))} км²")
    table.add_row(
        "Валюты",
        ", ".join(f"{v.get('name', '')} ({k})" for k, v in currencies.items()),
    )
    table.add_row("Языки", ", ".join(languages.values()))
    table.add_row("Флаг", country.get("flag", "—"))

    console.print(table)


def handle_random_dog():
    """
    Обрабатывает запрос на получение ссылки на случайное изображение собаки.

    Обращается к Dog CEO API и выводит ссылку на изображение
    в форматированной панели.
    """
    url = "https://dog.ceo/api/breeds/image/random"
    try:
        with console.status("[yellow]Ищем собаку...[/]"):
            data = get(url, timeout=15)
    except HttpError as e:
        console.print(Panel(str(e), title="[bold red]Ошибка запроса[/]", border_style="red"))
        return

    if isinstance(data, dict) and data.get("status") == "success":
        img_url = data.get("message", "URL не найден")
        console.print(
            Panel(
                f"[link={img_url}]{img_url}[/link]",
                title="[bold green]Найдена случайная собака![/]",
                border_style="green",
            )
        )
    else:
        console.print(
            Panel(
                "Не удалось получить изображение собаки.",
                title="[bold yellow]Ошибка[/]",
                border_style="yellow",
            )
        )


def main():
    """
    Главная функция, запускающая основной цикл программы.

    Отображает меню, принимает ввод пользователя и вызывает
    соответствующую функцию-обработчик.
    """
    menu = """
[bold]Меню:[/bold]
1. GET по URL
2. Страна
3. Случайная собака
4. Выход
    """
    actions = {
        "1": handle_get_by_url,
        "2": handle_country,
        "3": handle_random_dog,
    }

    while True:
        console.print(menu)
        choice = console.input("[bold cyan]Выберите пункт меню: [/]").strip()

        if choice == "4":
            console.print("[bold yellow]Выход.[/]")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            console.print("[bold red]Неверный выбор. Пожалуйста, попробуйте снова.[/]")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Программа прервана пользователем.[/]")
