from flask import jsonify
from app.services.minio_service import generate_image_presigned_urls
import logging

logger = logging.getLogger(__name__)

def get_image_urls_controller(request):
    logger.info("Received request for /image endpoint")
    try:
        data = request.get_json()
        image_paths = data.get('imagePaths')

        if not image_paths or not isinstance(image_paths, list):
            logger.warning("Invalid request body")
            return jsonify({'error': 'Invalid request. Provide imagePaths[]'}), 400

        urls, errors = generate_image_presigned_urls(image_paths)
        logger.info(f"Generated {len(urls)} presigned URLs, {len(errors)} errors")

        # Construct dynamic response
        if urls and not errors:
            return jsonify({'presignedUrls': urls}), 200
        elif errors and not urls:
            return jsonify({'errors': errors}), 400
        else:
            return jsonify({'presignedUrls': urls, 'errors': errors}), 206

    except Exception as e:
        logger.exception("Unexpected error during presigned URL generation")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500
