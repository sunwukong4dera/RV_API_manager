from config import MP_LINK, MP_TOKEN

import requests


def install_object_from_MPKB_to_MP10(
    database_name: str,
    pipeline_id: str
):
    """
    функция устанавливает данные из MPKB в MP10 табличные списки

    :param database_name: Название БД
    :param pipeline_id: Идентификаторы конвейеров, в которые устанавливаются компоненты

    :return: ответ сервера:
        Id - Идентификатор установки
        PipelineId - Идентификатор конвейера
    """
    url = f"https://{MP_LINK}/api-studio/siem/deploy"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name
    }
    body_params = {
        "deployParams": pipeline_id
    }

    response = requests.post(
            url,
            headers=headers,
            params=request_params,
            json=body_params,
            timeout=10
    )
    response.raise_for_status()

    return response.json()















