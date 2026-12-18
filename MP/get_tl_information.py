from config import MP_LINK, MP_TOKEN

import requests


def get_tl_information(
        database_name: str,
        tl_id: str,
):
    """
    Запрос для получения информации о табличном списке
    GET <Корневой URL API>:8091/api-studio/siem/tabular-lists/<Идентификатор списка>

    :param database_name: Название БД
    :param tl_id: Идентификатор списка

    :return: ответ сервера с информацией о табличном списке а также о его полях по пути ['Fields']
    """
    url = f"https://{MP_LINK}/api-studio/siem/tabular-lists/{tl_id}"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name,
    }

    response = requests.get(
        url,
        headers=headers,
        params=request_params,
        verify=False,
        timeout=10
    )
    response.raise_for_status()

    return response.json()


