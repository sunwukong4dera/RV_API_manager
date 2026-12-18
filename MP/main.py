from MP import (
    get_tl_information,
    search_tl_information,
    open_session,
    post_rule_to_MPKB,
    launch_tl_import,
    install_object_from_MPKB_to_MP10
)
from util import prepare_csv
from config import DATABASE_NAME


def main():
    current_tl_information = search_tl_information(DATABASE_NAME, 'test_white_list ')
    current_tl_information_id = current_tl_information['Rows'][0]['Id']
    print(f'{current_tl_information_id=}')
    tl_fields = get_tl_information(DATABASE_NAME, current_tl_information_id)['Fields']
    print(f'{tl_fields=}')

    rule = {
        "user": "user2",
        "hostname": "hostname2",
        "cmd": ".+"
    },
    csv_rule = prepare_csv(list(rule))
    session = open_session(DATABASE_NAME, current_tl_information_id, len(csv_rule))['SessionId']
    print(f'{session=}')
    post_rule_status = post_rule_to_MPKB(DATABASE_NAME, current_tl_information_id, session, csv_rule)
    print(f'{post_rule_status=}')
    launch_tl_import_status = launch_tl_import(DATABASE_NAME, current_tl_information_id, session)
    print(f'{launch_tl_import_status=}')
    install_status = install_object_from_MPKB_to_MP10(DATABASE_NAME)
    print(f'{install_status=}')



if __name__ == "__main__":
    main()
