import logging
import sys

from T3 import get_current_profile, get_incident
from config import PROJECT_DIR
from util import save_profile, setup_logging, get_incident_results
from MP import full_MP_push_scenario

logger = logging.getLogger(__name__)


def main():
    setup_logging()
    try:
        if len(sys.argv) > 1:
            identifier: str = sys.argv[1]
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

    except Exception as error:
        logger.exception(f'ошибка: {error}')
        raise
    finally:
        logging.shutdown()

if __name__ == '__main__':
    main()
