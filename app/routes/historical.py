from flask import Blueprint, request

from app.controllers.historical import generate_custom_playlist_controller, range_playlist_controller

historical_bp = Blueprint('historical', __name__)

# POST API to generate a streamable HLS playlist URL from given time range and device ID
@historical_bp.route("/storage/streaming/<orgId>/<deviceId>/historical/<dayFrom>/<dayTo>", methods=["POST"])
def get_historical_url(orgId, deviceId, dayFrom, dayTo):
  data = request.get_json()
  return generate_custom_playlist_controller(orgId, deviceId, dayFrom, dayTo)

# GET endpoint to return the actual .m3u8 playlist
@historical_bp.route('/storage/streaming/<orgId>/<deviceId>/historical/<dayFrom>/<dayTo>/playlist.m3u8')
def range_playlist(orgId, deviceId, dayFrom, dayTo):
  return range_playlist_controller(orgId, deviceId, dayFrom, dayTo)
   