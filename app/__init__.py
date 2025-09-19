from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import logging
from .utils.logger import setup_logger

def create_app():
    load_dotenv()

    app = Flask(__name__)
    CORS(app, supports_credentials=True)

    setup_logger()  # setup logging
    
    from .routes.live import live_bp
    from .routes.historical import historical_bp
    from .routes.image import image_bp

    app.register_blueprint(live_bp)
    app.register_blueprint(historical_bp)
    app.register_blueprint(image_bp)

    return app