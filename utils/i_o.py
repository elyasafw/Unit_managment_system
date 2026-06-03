import json


SOLDIERS = "soldiers.json"

def read_json():
    try:
        with open(SOLDIERS, 'r', encoding="utf8") as f:
            soldiers = json.load(f)
            if soldiers:
                return soldiers
            return []
    except FileNotFoundError as e:
        raise e
    except json.JSONDecodeError as e:
        raise e
    

def write_json(data):
    try:
        with open(SOLDIERS, 'w', encoding='utf8') as f:
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
            return True
    except PermissionError as e:
        raise e
    except OSError as e:
        raise e