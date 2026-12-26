import logging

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


logger = logging.getLogger('mpkb')
mp10_logger = logging.getLogger('mp10')


def full_MP_push_scenario(profile: dict, profile_tl_name: str):
    logger.debug(f'база данных: {DATABASE_NAME}')
    current_tl_information = search_tl_information(DATABASE_NAME, profile_tl_name)
    current_tl_information_id = current_tl_information['Rows'][0]['Id']
    logger.debug(f'идентификатор списка: {current_tl_information_id}')
    tl_fields: list = get_tl_information(DATABASE_NAME, current_tl_information_id)['Fields']

    if not isinstance(tl_fields, list) or not tl_fields:
        raise ValueError('сервис MP не вернул список колонок табличного списка')

    columns = set()
    for field in tl_fields:
        name = field.get('Name')
        if not isinstance(name, str) or not name:
            raise ValueError('не удалось определить название колонки MP')
        columns.add(name)

    missing = columns - profile.keys()
    extra = profile.keys() - columns
    if missing or extra:
        raise ValueError(
            f'колонки профиля и списка {profile_tl_name} не совпадают. '
            f'отсутствуют в профиле: {sorted(missing)}. лишние: {sorted(extra)}'
        )

    logger.info('соответствие колонок проверено')
    logger.debug(f'колонки списка: {sorted(columns)}')
    csv_rule = prepare_csv([profile])
    logger.debug(f'размер CSV: {len(csv_rule)} байт')

    session = open_session(DATABASE_NAME, current_tl_information_id, len(csv_rule))['SessionId']
    logger.info('сессия импорта открыта')
    logger.debug(f'идентификатор сессии: {session}')

    response = post_rule_to_MPKB(DATABASE_NAME, current_tl_information_id, session, csv_rule)
    logger.info('файл CSV загружен в MPKB')
    logger.debug(f'код ответа при загрузке: {response.status_code}')

    launch_tl_import(DATABASE_NAME, current_tl_information_id, session)
    logger.info('импорт запущен')
    install_status = install_object_from_MPKB_to_MP10(DATABASE_NAME)
    mp10_logger.info('запрос на установку успешно отправлен')
    mp10_logger.debug(f'ответ на запрос установки: {install_status}')
