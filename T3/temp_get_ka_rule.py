import json
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from profile_builder import build_profile


def main():
    data = PROJECT_DIR / 'data'
    asset = json.loads((data / 'KA_profile1.json').read_text(encoding='utf-8'))
    response = json.loads((data / '26-10-15855.json').read_text(encoding='utf-8'))
    incident = response['data']['result'][0]
    print(json.dumps(build_profile(incident, asset), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
