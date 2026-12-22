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


def full_MP_push_scenario(logger, profile: dict, profile_tl_name: str):
    logger.info(f'получение информации из базы {DATABASE_NAME=} по списку {profile_tl_name}')
    current_tl_information = search_tl_information(DATABASE_NAME, profile_tl_name)
    current_tl_information_id = current_tl_information['Rows'][0]['Id']
    logger.info(f'айди текущего табличного списка: {current_tl_information_id=}')
    tl_fields = get_tl_information(DATABASE_NAME, current_tl_information_id)['Fields']
    logger.info(f'поля табличного списка: {tl_fields=}')

    profiles_list = list()
    profiles_list.append(profile)
    logger.info(f'профили для преобразования в csv: {profiles_list=}')

    csv_rule = prepare_csv(profiles_list, logger)
    logger.info(f'открытие сессии...')
    session = open_session(DATABASE_NAME, current_tl_information_id, len(csv_rule))['SessionId']
    logger.info(f'открытая сессия: {session=}')

    logger.info(f'установка правила...')
    post_rule_status = post_rule_to_MPKB(DATABASE_NAME, current_tl_information_id, session, csv_rule)
    logger.info(f'установлено правило в MPKB. статус: {post_rule_status=}')
    logger.info(f'заупск импорта в MP10...')
    launch_tl_import_status = launch_tl_import(DATABASE_NAME, current_tl_information_id, session)
    logger.info(f'заупск импорта выполнен успешно. статус: {launch_tl_import_status=}')
    logger.info(f'установка в MP10...')
    install_status = install_object_from_MPKB_to_MP10(DATABASE_NAME)
    logger.info(f'установка записи выполнена успешно. статус: {install_status=}')
