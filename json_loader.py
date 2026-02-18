import json
from controllers.database import db
from controllers.models import Recipe

def load_recipes_from_json(json_path):
    try:
        with open(json_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        for key, item in data.items():
            existing = Recipe.query.filter_by(
                title=item.get("title")
            ).first()
            title = item.get("title")
            if not title:
                continue
            if existing:
                continue
            recipe = Recipe(
                cuisine=item.get("cuisine"),
                title=title,
                rating=float(item.get("rating") or 0),
                prep_time=int(item.get("prep_time") or 0),
                cook_time=int(item.get("cook_time") or 0),
                total_time=int(item.get("total_time") or 0),
                description=item.get("description") or "No description available",
                nutrients=item.get("nutrients") or {},
                serves=item.get("serves") or "not known"
            )

            db.session.add(recipe)

        db.session.commit()
        print("Recipes are loaded successfully!")

    except Exception as e:
        db.session.rollback()
        print(f"Error loading recipes: {e}")
