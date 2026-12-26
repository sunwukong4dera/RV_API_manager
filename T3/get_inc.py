from incidents import get_incidents_list
from util import get_incident_results


def get_incident(find_inc: str):
    return get_incident_results(
            get_incidents_list(
            limit=1,
            filter=[
                {
                    "property": "identifier",
                    "operator": "=",
                    "value": find_inc
                }
            ]
        )
    )[0]
