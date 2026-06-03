from pydantic import BaseModel


class NewSoldier(BaseModel):
    id : int
    full_name : str
    personal_number : str
    rank : str
    phone : str

class UpdateSoldier(BaseModel):
    full_name : str
    personal_number : str
    rank : str
    phone : str


def search_soldier(soldier_id,  soldiers_list):
    for soldier in soldiers_list:
        if soldier["id"] == soldier_id:
            return soldier
        
    return None


def ids_mapping(soldier_id, soldiers_list):
    existing_ids = [item["id"] for item in soldiers_list]
    return soldier_id in existing_ids