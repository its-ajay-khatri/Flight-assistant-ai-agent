# app/tools/redis_cache.py

import redis
import json
from config import REDIS_URL

client = redis.Redis.from_url(REDIS_URL)

# def get_cache(key):
#     data = client.get(key)
#     return json.loads(data) if data else None

# def set_cache(key, value, ttl=300):
#     client.setex(key, ttl, json.dumps(value))

def get_cache(key):
    # 🚫 Redis disabled
    return None


def set_cache(key, value, ttl=300):
    # 🚫 Redis disabled
    pass