from actives import get_profiling_rules
from util import parse_profiling_fields, get_incident_results


def get_current_profile(incident: dict):
    company, externalid = incident.get('company'), incident.get('externalid')
    company_name = company['name']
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
        raise 'Правило профилирования не получено'
    current_profiling_rule = profiling_rules[0]

    field_match: str = current_profiling_rule['field_ap_field_match']
    parsed_fields: dict = parse_profiling_fields(field_match)

    return_profile = {}
    for key, value in parsed_fields.items():
        return_profile[key] = incident[value]

    return return_profile
