from controllers.database import db
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import JSON


class Recipe(db.Model):
    __tablename__ = 'recipes'

    id = db.Column(db.Integer, primary_key=True)
    cuisine = db.Column(db.String(255), nullable=False)
    title = db.Column(db.String(255), nullable=False, unique=True)
    rating = db.Column(db.Float, nullable=False)
    prep_time = db.Column(db.Integer, nullable=False)
    cook_time = db.Column(db.Integer, nullable=False)
    total_time = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=False)
    nutrients = db.Column(JSON, nullable=True)
    serves = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "cuisine": self.cuisine,
            "title": self.title,
            "rating": self.rating,
            "prep_time": self.prep_time,
            "cook_time": self.cook_time,
            "total_time": self.total_time,
            "description": self.description,
            "nutrients": self.nutrients,
            "serves": self.serves
        }

    def __repr__(self):
        return f"<Recipe {self.title}>"
