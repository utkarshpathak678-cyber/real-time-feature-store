from redis_client import get_cache, set_cache
from db import get_from_db

def get_feature(entity_id):
    data = get_cache(entity_id)
    if data:
        return data
    
    data = get_from_db(entity_id)
    set_cache(entity_id, data)
    return data