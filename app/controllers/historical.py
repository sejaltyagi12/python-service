from flask import jsonify, Response, request
from app.services.mongo_service import fetch_segments_from_mongodb
from app.services.minio_service import generate_historical_segment_presigned_url
from app.config import Config
from dateutil import parser


# POST: Return a playlist URL given orgId, deviceId, and date range
def generate_custom_playlist_controller(orgId, deviceId, dayFrom, dayTo):
    try:
        # Validate dates
        start_dt = parser.isoparse(dayFrom)
        end_dt = parser.isoparse(dayTo)
    except Exception as e:
        return jsonify({"error": f"Invalid date format: {e}"}), 400

    playlist_url = (
        f"http://{request.host}/storage/streaming/{orgId}/{deviceId}/historical/"
        f"{dayFrom}/{dayTo}/playlist.m3u8"
    )
    return jsonify({"url": playlist_url})


# GET: Serve the actual playlist
def range_playlist_controller(orgId, deviceId, dayFrom, dayTo):
    try:
        start_dt = parser.isoparse(dayFrom)
        end_dt = parser.isoparse(dayTo)
    except Exception as e:
        return jsonify({"error": f"Invalid date format: {e}"}), 400

    segment_paths = fetch_segments_from_mongodb(orgId, deviceId, start_dt, end_dt)

    if not segment_paths:
        return jsonify({"error": "No segments found for the given range"}), 404

    playlist = "#EXTM3U\n"
    playlist += "#EXT-X-VERSION:3\n"
    playlist += f"#EXT-X-TARGETDURATION:{Config.TARGET_DURATION}\n"
    playlist += "#EXT-X-MEDIA-SEQUENCE:0\n"

    for segment in segment_paths:
        try:
            presigned_url = generate_historical_segment_presigned_url(segment)
            playlist += f"#EXTINF:{float(Config.TARGET_DURATION):.1f},\n{presigned_url}\n"
        except Exception as e:
            print(f"Failed to generate presigned URL for segment: {segment} - {e}")
            continue

    playlist += "#EXT-X-ENDLIST\n"
    return Response(playlist, mimetype="application/vnd.apple.mpegurl") 