from copy import copy
import json
import logging
import csv

from pathlib import Path
from datetime import datetime, timedelta, timezone
from io import StringIO


def write_to_json_file(filename: str | Path, data) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_profile(identifier: str, profile: dict, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S_%f')
    path = directory / f"{timestamp}_{identifier}_profile.json"
    write_to_json_file(path, profile)
    return path


def get_oldest(incidents: list[dict]) -> dict | None:
    if not incidents:
        return None

    return min(
        incidents,
        key=lambda incident: datetime.strptime(
            incident["creation"],
            "%Y-%m-%dT%H:%M:%S.%fZ"
        )
    )


def get_extend_filter(filename: str, company: int, externalid: str) -> list | None:
    composite_identifier = f'{company}.{externalid}'
    with open(filename, 'r', encoding='utf-8') as f:
        data: list = json.load(f)
        if not isinstance(data, list) or any(not isinstance(item, dict) for item in data):
            raise ValueError('Файл правил должен содержать список словарей')
        current_filters: list | None = next(
            (i[composite_identifier] for i in data if composite_identifier in i)
            , None
        )
        if current_filters is not None and (
            not isinstance(current_filters, list)
            or any(not isinstance(item, dict)
            or not {'property', 'value'} <= item.keys()
            for item in current_filters)
        ):
            raise ValueError(f'Неверный формат правила {composite_identifier}')
        return current_filters


def extend_filter_last_n_hours(current_filters: list, hours: int, creation: str) -> list:
    """поиск инцидентов за <hours> часов до создания текущей карточки"""
    current_creation = datetime.strptime(
        creation, "%Y-%m-%dT%H:%M:%S.%fZ"
    ).replace(tzinfo=timezone.utc)
    last_n_hours = (
            current_creation - timedelta(hours=hours)
    ).isoformat(timespec="milliseconds").replace("+00:00", "Z")

    filter_last_n_hours = [
        {
            "property": "creation",
            "operator": ">=",
            "value": last_n_hours
        }
    ]
    new_filters = current_filters.copy()
    new_filters.extend(filter_last_n_hours)

    return new_filters


def get_incident_results(response: dict) -> list:
    if not isinstance(response, dict) or response.get('success') is not True:
        raise ValueError('API не подтвердил успешное выполнение запроса')
    data = response.get('data')
    if not isinstance(data, dict) or not isinstance(data.get('result'), list):
        raise ValueError('В ответе API отсутствует список data.result')
    return data['result']


class ConsoleFormatter(logging.Formatter):
    def format(self, record):
        # traceback остаётся только в файле
        summary = copy(record)
        summary.exc_info = None
        summary.exc_text = None
        return super().format(summary)


def setup_logging(identifier: str) -> Path:
    logs_directory = Path(__file__).resolve().parent / 'logs'
    logs_directory.mkdir(parents=True, exist_ok=True)
    started_at = datetime.now().strftime('%Y-%m-%d_%H-%M-%S_%f')
    log_path = logs_directory / f'autoprofiling_{identifier}_{started_at}.log'

    fmt = '%(asctime)s | %(levelname)-8s | %(name)-10s | %(message)s'
    file_handler = logging.FileHandler(log_path, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(fmt, datefmt='%Y-%m-%d %H:%M:%S'))

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(ConsoleFormatter(fmt, datefmt='%H:%M:%S'))

    logging.getLogger('urllib3').setLevel(logging.WARNING)
    logging.getLogger('requests').setLevel(logging.WARNING)
    logging.basicConfig(
        level=logging.DEBUG,
        handlers=[file_handler, console_handler],
        force=True,
    )
    return log_path


def match_company_id(company_id: int) -> str | None:
    from config import COMPANIES_PATH

    with open(COMPANIES_PATH, 'r', encoding='utf-8') as f:
        companies: dict = json.load(f)
    companies_list: list[dict] = companies["data"]
    company_name: str | None = next(
        (company.get('name') for company in companies_list if int(company.get('id')) == company_id),
        None
    )
    return company_name


def parse_profiling_fields(field: str) -> dict:
    """
    функция парсит поля для профилирования из строчного поля КА

    :param: field - строчный список полей формата <поле MP10>=<поле парсера>\n

    :returns: возвращает словарь с распаршенными значениями
    """
    parsed_dict: dict[str, str] = {}

    for line in field.rstrip('\n').split('\n'):
        key, value = line.split('=', 1)
        parsed_dict[key] = value

    return parsed_dict


def prepare_csv(records: list[dict], delimiter: str=';') -> bytes:
    """
    функция преобразует список словарей в csv формат

    :param: records - словарь с полями и их значениями

    :returns: возвращает csv строку с распаршенными значениями
    """
    buffer = StringIO()
    current_fieldnames = list(records[0].keys())
    writer = csv.DictWriter(
        buffer,
        fieldnames=current_fieldnames,
        delimiter=delimiter,
        quoting=csv.QUOTE_ALL,
        lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(records)

    return buffer.getvalue().encode('utf-8')
