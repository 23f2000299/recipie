from flask import Blueprint, request, jsonify
from controllers.models import Recipe
from controllers.database import db
from sqlalchemy import and_, or_, func, cast, Integer


api = Blueprint("api", __name__)

@api.route("/api/recipes", methods=["GET"])
def get_recipes():
    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 10, type=int)

    query = Recipe.query.order_by(Recipe.rating.desc())

    total = query.count()

    recipes = query.offset((page - 1) * limit).limit(limit).all()

    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "data": [recipe.to_dict() for recipe in recipes]
    })

@api.route("/api/recipes/search", methods=["GET"])
def search_recipes():
    query = Recipe.query
    title = request.args.get("title")
    
    if title:
        query = query.filter(Recipe.title.ilike(f"%{title}%"))
    cuisine = request.args.get("cuisine")
    if cuisine:
        query = query.filter(Recipe.cuisine.ilike(f"%{cuisine}%"))

    rating_param = request.args.get("rating")
    if rating_param:
        query = apply_numeric_filter(query, Recipe.rating, rating_param)

    total_time_param = request.args.get("total_time")
    if total_time_param:
        query = apply_numeric_filter(query, Recipe.total_time, total_time_param)

    calories_param = request.args.get("calories")
    if calories_param:
        calories_column = cast(
            func.replace(func.json_extract(Recipe.nutrients, "$.calories")," kcal",""),Integer)
        query = apply_numeric_filter(query, calories_column, calories_param)

    results = query.all()

    return jsonify({
        "count": len(results),
        "data": [recipe.to_dict() for recipe in results]})

def apply_numeric_filter(query, column, param):
    if param.startswith(">="):
        return query.filter(column >= float(param[2:]))
    elif param.startswith("<="):
        return query.filter(column <= float(param[2:]))
    elif param.startswith(">"):
        return query.filter(column > float(param[1:]))
    elif param.startswith("<"):
        return query.filter(column < float(param[1:]))
    elif param.startswith("="):
        return query.filter(column == float(param[1:]))
    else:
        return query
