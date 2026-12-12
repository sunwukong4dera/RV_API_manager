import logging
import sys

from T3 import get_profiling_incident, build_profile, get_profiling_asset
from config import PROJECT_DIR
from util import save_profile, setup_logging

logger = logging.getLogger(__name__)


def main():
    setup_logging()
    try:
        if len(sys.argv) > 1:
            identifier: str = sys.argv[1]
            incident = get_profiling_incident(identifier)
            asset = get_profiling_asset(incident)
            profile = build_profile(incident, asset)
            path = save_profile(profile, PROJECT_DIR / 'profiles')
            logger.info(f'Профиль для {identifier} сохранён в {path}')
    except Exception as error:
        logger.exception(f'{error}')
        raise
    finally:
        logging.shutdown()

if __name__ == '__main__':
    main()
