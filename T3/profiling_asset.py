import json

from actives import get_asset_data
from config import ASSET_PROFILING_RULES


def get_profiling_asset(incident: dict) -> dict:
    company, externalid = incident.get('company'), incident.get('externalid')
    company_name = company.get('name')
    filters = [
        {
            'property': 'company',
            'operator': '=',
            'value': company_name
        },
        {
            'property': 'externalid',
            'operator': '=',
            'value': externalid
        },
    ]
    params = {
        'fields': 'company,externalid,white_list_fields,parser_matches',
        'filter': json.dumps(filters),
        'limit': 2
    }
    response = get_asset_data(params, ASSET_PROFILING_RULES).json()
    rows = response.get('data')
    return rows[0]
