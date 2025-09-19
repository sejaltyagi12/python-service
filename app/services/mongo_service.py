from pymongo import MongoClient, DESCENDING
from app.config import Config

try:
    mongo_client = MongoClient(Config.MONGO_URI)
    mongo_collection = mongo_client[Config.MONGO_DB][Config.MONGO_COLLECTION]
    # Ping DB to test connection
    mongo_client.admin.command("ping")
    print("MongoDB connection established.")
except Exception as e:
    print(f"MongoDB connection failed: {e}")

def fetch_segments_from_mongodb(org_id, device_id, start_dt, end_dt):
    print(f"Fetching segments for org: {org_id}, {device_id} between {start_dt} and {end_dt}")
    query = {
        Config.ORGANIZATION: org_id,    
        Config.DEVICE_ID: device_id,
        Config.CREATED_AT: {
            "$gte": start_dt,
            "$lte": end_dt
        }
    }
    projection = {"_id": 0, Config.OBJECT_PATH: 1}

    try:
        print('query ', query)
        results = mongo_collection.find(query, projection).sort("recorded_at", 1)
        segment_keys = [doc[Config.OBJECT_PATH] for doc in results]

        # Deduplicate object keys
        segment_keys = list(set(segment_keys))

        # Sort them to maintain chronological order
        segment_keys.sort()
        print(f"Retrieved {len(segment_keys)} segment keys from MongoDB.")
        return segment_keys
    except Exception as e:
        print(f"MongoDB query failed: {e}")
        return []


def get_latest_segment(org_id, device_id):
    return mongo_collection.find_one(
        {"orgID": org_id, "deviceID": device_id},
        sort=[("createdAt", DESCENDING)]
    )
