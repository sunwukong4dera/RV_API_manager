from util import csv_line


def build_profile(incident: dict, asset: dict) -> dict:
    company = incident['company']
    company_name = company['name'] if isinstance(company, dict) else company

    fields = [field.strip() for field in asset['white_list_fields'].split('|')]
    matches: dict = asset['parser_matches']
    if set(fields) != set(matches):  # неправильно соотнесли в КА
        raise ValueError('Поля в white_list_fields и parser_matches должны совпадать без повторов')

    profile = {}
    for field in fields:
        source = matches[field]
        if source == '.+':
            profile[field] = '.+'
            continue
        if source not in incident:
            raise ValueError(f'В инциденте отсутствует поле {source} для {field}') # неправильно указали в КА
        profile[field] = incident[source]

    return {
        'identifier': incident['identifier'],
        'organization': company_name,
        'externalid': asset['externalid'],
        'incident_key': f"{company_name}_{asset['externalid']}",
        'profile': profile,
        'key_value_line': csv_line([f'{key}={value}' for key, value in profile.items()]),
        'value_line': csv_line(list(profile.values())),
    }
