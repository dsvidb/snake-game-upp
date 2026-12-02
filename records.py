import os
import json
from datetime import datetime
from config import RECORDS_FILE

def load_records():
    if os.path.exists(RECORDS_FILE):
        try:
            with open(RECORDS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('highScore', 0), data.get('records', [])
        except Exception:
            pass
    return 0, []

def save_record(new_score, final_speed):
    high_score, records = load_records()
    is_new_high = False

    if new_score > high_score:
        high_score = new_score
        is_new_high = True

    if new_score > 0:
        entry = {
            'score': new_score,
            'speed': final_speed,
            'date': datetime.now().strftime('%d.%m.%Y %H:%M')
        }
        records.append(entry)
        records.sort(key=lambda x: x.get('score', 0), reverse=True)
        records = records[:10]

    try:
        with open(RECORDS_FILE, 'w', encoding='utf-8') as f:
            json.dump({'highScore': high_score, 'records': records}, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

    return high_score, records, is_new_high
