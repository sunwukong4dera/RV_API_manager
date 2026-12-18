from config import MP_LINK, MP_TOKEN, MP_CERT_PATH

import requests


def search_tl_information(
        database_name: str,
        tl_name: str
):
    """
    Запрос для поиска объекта в БД
    POST <Корневой URL API>:8091/api-studio/siem/objects/list

    :param database_name: Название БД
    :param tl_name: название табличного списка

    :return: ответ сервера с полями табличного списка по пути ['Rows'][0]['Id']
    """
    url = f"https://{MP_LINK}/api-studio/siem/objects/list"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {MP_TOKEN}"
    }
    request_params = {
        "contentDatabase": database_name
    }
    body_params = {
	  "search": tl_name,
	  "folderId": None,
	  "recursive": True,
	  "groupId": None,
	  "withoutGroups": False,
	  "skip": 0,
	  "take": 50,
	  "filters": {
	    "SiemObjectType": [
	      "TabularList"
	    ]
	  },
	  "sort": [
	    {
	      "name": "objectId",
	      "order": 0,
	      "type": 0
	    }
	  ]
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
