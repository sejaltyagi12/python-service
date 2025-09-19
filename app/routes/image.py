from flask import Blueprint, request
from app.controllers.image import get_image_urls_controller

image_bp = Blueprint('image', __name__)

@image_bp.route('/image', methods=['POST'])
def get_image_urls():
    return get_image_urls_controller(request)
