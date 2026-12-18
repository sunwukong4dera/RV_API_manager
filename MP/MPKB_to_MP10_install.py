from config import MP_LINK, MP_TOKEN

import requests


def get_pipeline_id(
    database_name: str
):
    """
    фцнкция получает идентификаторы конвееров

    :param database_name: Название БД

    curl -k -X GET --location 'https://<FQDN или IP-адрес Knowledge Base>:8091/api-studio/siem/pipelines?contentDatabase=<Название БД>' \
    --header 'Accept: application/json' \
    --header 'Content-Type: application/x-www-form-urlencoded' \
    --header 'Authorization: Bearer <Токен>'

    """
    url = f"https://{MP_LINK}/api-studio/siem/pipelines"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name
    }
    response = requests.get(
        url,
        headers=headers,
        params=request_params,
        verify=False,
        timeout=10
    )
    response.raise_for_status()

    return [pipeline_info['Id'] for pipeline_info in response.json()]


def install_object_from_MPKB_to_MP10(
    database_name: str
):
    """
    функция устанавливает данные из MPKB в MP10 табличные списки

    :param database_name: Название БД

    :return: В ответ на успешный запрос сервис возвращает код 200 (OK).
     Ответ может содержать поля, описанные в таблице ниже.
        Id - Идентификатор установки
        PipelineId - Идентификатор конвейера
    """
    url = f"https://{MP_LINK}/api-studio/siem/deploy"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name
    }
    pipeline_id = get_pipeline_id(database_name)

    response = requests.post(
            url,
            headers=headers,
            params=request_params,
            json=pipeline_id,
            verify=False,
            timeout=10
    )
    response.raise_for_status()

    return response.json()















