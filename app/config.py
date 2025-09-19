import os

class Config:
    MINIO_ENDPOINT   = os.getenv("MINIO_ENDPOINT")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY")
    MINIO_REGION     = os.getenv("MINIO_REGION")

    MONGO_URI = os.getenv("MONGO_URI")
    MONGO_DB = os.getenv("MONGO_DB")
    MONGO_COLLECTION = os.getenv("MONGO_COLLECTION")
    ORGANIZATION = os.getenv("ORGANIZATION")
    DEVICE_ID = os.getenv("DEVICE_ID")
    CREATED_AT = os.getenv("CREATED_AT")
    OBJECT_PATH = os.getenv("OBJECT_PATH")

    TARGET_DURATION= int(os.getenv("TARGET_DURATION"))
