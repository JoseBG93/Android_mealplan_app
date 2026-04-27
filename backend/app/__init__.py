# This is the most important file in the backend.

# App factory. It builds and configures the entire Flask app from scratch every time it's called.
def create_app(config_name=None):
    app = Flask(__name__) # '__name__' tells Flask where the app package lives. Flask uses this to locate templates, static files, and the instance folder.


# Imports
import os
from flask import Flask
from flask_cors import CORS
from app.extensions import db, migrate, jwt, bcrypt, limiter
from app.config import config_map
from app.api.health import health_bp

environ.get('FLASK_ENV', 'development')
app.config.from_object(config_map[config_name]) 
# 'from_object' reads all the uppercase class attributes from your config class
# and copies them into Flask's internal config dictionary.

app.config["SECRET_KEY"]

app.register_blueprint(health_bp, url_prefix="/api")
# register_blueprint attaches a group of routes to the app. 
# The 'url_prefix="/api"' means every route defined in that blueprint automatically gets '/api' prepended
# so a route defined as '/health' becomes '/api/health'.

db.init_app(app)
migrate.init_app(app, db) # It takes two arguments because Alembic needs to inspect your models through SQLAlchemy to generate migrations.
jwt.init_app(app)
bcrypt.init_app(app)
limiter.init_app(app)
CORS(app) # It does not use the late binding pattern. It's applied directly. No need to import the CORS instance anywhere else in the project.

return app