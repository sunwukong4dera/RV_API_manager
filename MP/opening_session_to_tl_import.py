from config import MP_LINK, MP_TOKEN

import requests


def open_session(
        database_name: str,
        tl_id: str,
        fileSize: int
):
    """
    Запрос для открытия сессии импорта записей в табличный список
    POST <Корневой URL API>:8091/api-studio/siem/tabular-lists/<Идентификатор списка>/import

    :param database_name: Название БД
    :param tl_id: идентификатор табличного списка
    :param fileSize: Размер CSV-файла с записями в байтах

    :return: В ответ на успешный запрос сервис возвращает код 201 (Created). Ответ может содержать SessionId
    """
    url = f"https://{MP_LINK}/api-studio/siem/tabular-lists/{tl_id}/import"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name,
    }
    body_params = {
        "fileSize": fileSize,
    }

    response = requests.post(
        url,
        headers=headers,
        params=request_params,
        json=body_params,
        verify=False,
        timeout=10
    )
    response.raise_for_status()

    return response.json()
