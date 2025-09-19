from flask import Blueprint
from app.controllers.live import get_live_playlist_url_controller, live_playlist_controller

live_bp = Blueprint("live_stream", __name__)

@live_bp.route("/storage/streaming/<orgId>/<deviceId>/live")
def get_live_url(orgId, deviceId):
    return get_live_playlist_url_controller(orgId, deviceId)

@live_bp.route("/storage/streaming/<orgId>/<deviceId>/live/playlist.m3u8")
def live_playlist(orgId, deviceId):
    return live_playlist_controller(orgId, deviceId)

def register_routes(app):
    app.register_blueprint(live_bp)