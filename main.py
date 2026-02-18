from flask import Flask
from controllers.config import Config
from controllers.database import db
from controllers.models import *
from json_loader import load_recipes_from_json
from controllers.routes import api


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
app.register_blueprint(api)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        load_recipes_from_json("recipes.json")
    app.run(debug=True)
