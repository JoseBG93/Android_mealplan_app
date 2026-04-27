# This file instantiates every Flask extension without binding them to the app yet. 
# This is the late binding pattern — you create the objects here, and the app factory
# calls 'init_app()' on each one to connect them to Flask.

from flask_sqlalchemy import SQLAlchemy # Create an instance called db. This is the database object every model will import to define tables.
from flask_migrate import Migrate # Create an instance called migrate. This connects Alembic to your Flask app for database migrations.
from flask_jwt_extended import JWTManager # Create an instance called jwt. This handles all JWT token operations (creation, validation, blocklisting)
from flask_bcrypt import Bcrypt # Create an instance called bcrypt. This provides the hashing functions for PINs.
from flask_limiter import Limiter # Create an instance called limiter. This handles rate limiting for API endpoints.

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()
bcrypt = Bcrypt()
limiter = Limiter(key_func=lambda: "global")
 # The key_func parameter tells the limiter how to identify each client 
 # — which requests belong to the same person. For now, lambda: "global" is a placeholder that treats everyone as one user.