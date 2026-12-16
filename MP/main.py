from MP import get_tl_information, search_tl_information, open_session
from util import get_file_size

import json

DATABASE_NAME = 'product_base'


def main():
    current_tl_information = search_tl_information(DATABASE_NAME, 'Application_Process_RCE')
    current_tl_information_id = current_tl_information['Rows'][0]['Id']

    # tl_fields = get_tl_information(DATABASE_NAME, current_tl_information_id)['Fields']

    # session = open_session(DATABASE_NAME, current_tl_information_id)
    # print(json.dumps(session, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
