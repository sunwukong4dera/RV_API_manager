import logging

from actives import get_profiling_rules
from util import parse_profiling_fields


logger = logging.getLogger('profiling')


def get_current_profile(incident: dict):
    company, externalid = incident.get('company'), incident.get('externalid')
    company_name = company['name']
    logger.info(f'организация: {company_name}, externalid: {externalid}')
    current_filter = [
        {
            "property": "name",
            "operator": "=",
            "value": externalid
        },
        {
            "property": "field_ap_company",
            "operator": "=",
            "value": company_name
        }
    ]
    profiling_rules: list | None = get_profiling_rules(
        limit=1,
        fields='name,field_ap_company,field_ap_field_match,field_ap_tl_name',
        filter=current_filter
    ).get('data')

    if not profiling_rules:
        raise ValueError('правило профилирования не получено')
    current_profiling_rule = profiling_rules[0]
    current_profiling_name = current_profiling_rule['field_ap_tl_name']

    logger.info(f'получено правило для списка {current_profiling_name}')
    field_match: str = current_profiling_rule['field_ap_field_match']
    parsed_fields: dict = parse_profiling_fields(field_match)

    return_profile = {}
    for key, value in parsed_fields.items():
        if value not in incident:
            raise ValueError(f'в инциденте отсутствует поле {value}')
        if incident[value] in (None, ''):
            raise ValueError(f'поле {value} не заполнено')

        return_profile[key] = incident[value]

    logger.info(f'количество полей в профиле: {len(return_profile)}')
    return current_profiling_name, return_profile
