from util import get_incident_results

from incidents import get_incidents_list


def get_profiling_incident(identifier: str) -> dict:
    filters = [
        {
            'property': 'identifier',
            'operator': '=',
            'value': identifier
        }
    ]
    response = get_incidents_list(limit=1, filter=filters)
    incidents = get_incident_results(response)
    return incidents[0]
