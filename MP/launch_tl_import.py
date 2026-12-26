from config import MP_LINK, MP_TOKEN

import requests


def launch_tl_import(
        database_name: str,
        tl_id: str,
        session_id: str,
        matching_rows_activation: str='LeaveAsIs'
):
    """
    Запрос для запуска импорта записей в табличный список
    POST <Корневой URL API>:8091/api-studio/siem/tabular-lists/<Идентификатор списка>/import/<Идентификатор сессии>

    :param database_name: Название БД
    :param tl_id: идентификатор табличного списка
    :param session_id: идентификатор сессии импорта записей
    :param matching_rows_activation: Выбор действия с записями при совпадении значений ключевых колонок
                                   (для табличного списка типа «справочник»):
        Activate — активировать неактивную запись и перезаписать данные в ней,
            если импортируемые данные отличаются от данных в табличном списке;
        LeaveAsIs — перезаписать существующую запись

    :return: В ответ на успешный запрос сервис возвращает код 201 (Created)
             Ответ может содержать поля, описанные в таблице ниже.
             Total Количество записей в файле
             Successful Количество импортированных записей
             Failed Количество пропущенных записей
    """
    url = f"https://{MP_LINK}/api-studio/siem/tabular-lists/{tl_id}/import/{session_id}"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name,
    }
    body_params = {
        "matchingRowsActivation": matching_rows_activation,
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
