from flask import jsonify, Response
from urllib.parse import urlparse
import os
import re

from app.services.mongo_service import get_latest_segment
from app.services.minio_service import generate_live_segment_presigned_url
from app.config import Config

def get_live_playlist_url_controller(orgId, deviceId):
    playlist_url = f"/storage/streaming/{orgId}/{deviceId}/live/playlist.m3u8"
    return jsonify({"playlistUrl": playlist_url})

def live_playlist_controller(orgId, deviceId):
    latest_segment = get_latest_segment(orgId, deviceId)
    if not latest_segment:
        return Response("No segment found", status=404)

    try:
        presigned_url = generate_live_segment_presigned_url(
            # bucket=orgId,
            segment_path=latest_segment["path"]
        )
    except Exception as e:
        return Response(f"Error generating presigned URL: {str(e)}", status=500)

    # Extract media sequence from filename
    filename = os.path.basename(urlparse(presigned_url).path)
    match = re.search(r'_(\d+)\.ts$', filename)
    media_sequence = int(match.group(1)) if match else 0

    m3u8_content = f"""#EXTM3U
#EXT-X-VERSION:3
#EXT-X-TARGETDURATION:{Config.TARGET_DURATION}
#EXT-X-MEDIA-SEQUENCE:{media_sequence}
#EXTINF:{float(Config.TARGET_DURATION):.1f},
{presigned_url}
"""

    return Response(m3u8_content, mimetype="application/vnd.apple.mpegurl")