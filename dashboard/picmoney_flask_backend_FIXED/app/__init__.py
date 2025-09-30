from flask import Flask
from flask_cors import CORS
from .config import get_settings
from .db import init_db
from .routes.health import bp as health_bp
from .routes.kpis import bp as kpis_bp
from .routes.players import bp as players_bp
from .routes.transactions import bp as tx_bp
from .routes.merchants import bp as merchants_bp

def create_app():
    app = Flask(__name__)
    CORS(app)
    settings = get_settings()
    app.config["SETTINGS"] = settings

    init_db(settings.DATABASE_URL)

    app.register_blueprint(health_bp, url_prefix="/api")
    app.register_blueprint(kpis_bp, url_prefix="/api/kpis")
    app.register_blueprint(players_bp, url_prefix="/api")
    app.register_blueprint(tx_bp, url_prefix="/api")
    app.register_blueprint(merchants_bp, url_prefix="/api")

    @app.get("/")
    def root():
        return {"ok": True, "service": "picmoney-backend", "version": "0.2.1"}

    return app
