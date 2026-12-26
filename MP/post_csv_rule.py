from config import MP_LINK, MP_TOKEN

import requests


def post_rule_to_MPKB(
        database_name: str,
        tl_id: str,
        session_id: str,
        csv_data: bytes,
        is_last_part: bool=True
):
    """
    Запрос для загрузки CSV-файла с записями для импорта в табличный список в MPKB
    /api-studio/siem/tabular-lists/<Идентификатор списка>/import/<Идентификатор сессии>/upload

    :param tl_id: идентификатор табличного списка
    :param session_id: идентификатор сессии импорта записей
    :param database_name: Название БД
    :param is_last_part: Признак того, что загружаемая часть данных является последней в последовательности.
                        Допустимые значения:
                        true — загружаемая часть данных является последней;
                        false — загружаемая часть данных не является последней и необходимо ожидать последующие части
    :param csv_data: строка данных в виде csv передаваемых на запись

    В теле запроса (в представлении row text) необходимо указать записи для импорта.
    Первая строка должна содержать названия колонок, вторая и последующие строки — значения колонок.
     Одна строка должна соответствовать одной записи.
     Названия и значения колонок должны быть заключены в кавычки и разделены точкой с запятой.

     POST https://localhost:8091/api-studio/siem/tabular-lists/3fd59caf-80eb-4963-b0ca-4ab87b19b988/import/d0c2f332-1903-4471-a1cf-5ebc0c9140cd/upload?contentDatabase=siem_content_for_test&isLastPart=true
	"First_column";"Second_column"
	"Row 1";"212"

    :return: отет на запрос
    """
    url = f"https://{MP_LINK}/api-studio/siem/tabular-lists/{tl_id}/import/{session_id}/upload"

    headers = {
        "Content-Type": "text/plain",
        "Authorization": f"Bearer {MP_TOKEN}"
    }

    request_params = {
        "contentDatabase": database_name,
        "isLastPart": str(is_last_part).lower()
    }

    response = requests.post(
        url,
        headers=headers,
        params=request_params,
        data=csv_data,
        verify=False,
        timeout=10
    )
    response.raise_for_status()

    return response
