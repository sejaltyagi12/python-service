from minio import Minio
from minio.error import S3Error
from datetime import datetime, timedelta
from app.config import Config
import logging

logger = logging.getLogger(__name__)

minio_client = Minio(
    Config.MINIO_ENDPOINT,
    access_key=Config.MINIO_ACCESS_KEY,
    secret_key=Config.MINIO_SECRET_KEY,
    secure=False,
    region=Config.MINIO_REGION
)


#Function to generate presigned urls of the historical video segments
def generate_historical_segment_presigned_url(segment_path):
    # Split into bucket and object_name
    parts = segment_path.split('/', 1)
    bucket_name = parts[0]                     # '6834442c03f3854043ec6c95'
    object_name = parts[1]                     # '6839a2891012890cf5aabd8c/videos/...'

    return minio_client.presigned_get_object(
        bucket_name,
        object_name,
        expires=timedelta(hours=168)
    )


#Function to generate presigned urls of the latest live segments
def generate_live_segment_presigned_url(segment_path):
    parts = segment_path.strip('/').split('/', 1)  # Split into orgId and the rest
    if len(parts) != 2:
        raise ValueError("Invalid path format. Expected format: 'orgId/device-id/live/video.ts'")

    bucket = parts[0]
    object_path = parts[1]

    return minio_client.presigned_get_object(
        bucket_name=bucket,
        object_name=object_path,
        expires=timedelta(minutes=10)
    )


#Function to generate presigned urls of the image paths
def generate_image_presigned_urls(image_paths):
    urls = []
    errors = []

    for path in image_paths:
        parts = path.split('/', 1)
        if len(parts) != 2:
            errors.append({'path': path, 'error': 'Invalid path format'})
            continue

        bucket, object_name = parts

        # Check if bucket exists
        if not minio_client.bucket_exists(bucket):
            errors.append({'error': 'Bucket does not exist'})
            logger.error(f"Bucket does not exist: {bucket}")
            continue

        # Check if object exists
        try:
            minio_client.stat_object(bucket, object_name)
        except Exception as e:
            errors.append({'error': 'Object not found'})
            logger.error(f"Object not found in bucket '{bucket}': {object_name}")
            continue

        # Generate URL if all checks pass
        try:
            url = minio_client.presigned_get_object(
                bucket_name=bucket,
                object_name=object_name,
                expires=timedelta(hours=168)
            )
            urls.append(url)
        except Exception as e:
            logger.error(f"Failed to generate presigned URL for {path}: {str(e)}")
            errors.append({'path': path, 'error': 'Error generating URL'})

    return urls, errors
