import logging
import sys

import requests

from T3 import get_current_profile, get_incident
from config import PROJECT_DIR
from util import save_profile, setup_logging
from MP import full_MP_push_scenario

logger = logging.getLogger(__name__)


def main():
    if len(sys.argv) < 2:
        sys.exit('Укажите идентификатор инцидента: python main.py <identifier>')

    identifier = sys.argv[1]
    try:
        setup_logging(identifier)
        logger.info(f'получение инцидента {identifier}...')
        incident = get_incident(identifier)
        logger.info('инцидент получен.')

        logger.info(f'получение профиля...')
        profile_tl_name, profile = get_current_profile(incident, logger)
        logger.info(f'итоговый профиль: {profile}')
        save_profile_path = save_profile(identifier, profile, PROJECT_DIR / 'profiles')
        logger.info(f'профиль для {identifier} сохранён в {save_profile_path}')

        logger.info(f'установка профиля в табличный список MP... ')
        full_MP_push_scenario(logger, profile, profile_tl_name)

    except requests.Timeout:
        logger.exception('превышено время ожидания ответа сервера')
    except requests.ConnectionError:
        logger.exception('не удалось установить соединение с сервером')
    except requests.HTTPError as error:
        logger.exception(f'ошибка HTTP: {error.response.status_code}')
    except requests.RequestException:
        logger.exception('ошибка при выполнении запроса')
    except ValueError as error:
        logger.error(f'{error}')
    except Exception:
        logger.exception('непредвиденная ошибка автопрофилирования')
    else:
        return
    finally:
        logging.shutdown()

    sys.exit(1)


if __name__ == '__main__':
    main()
