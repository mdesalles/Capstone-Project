
from flask import Flask, render_template, request
import re


app = Flask(__name__)

# Common allergens and their possible ingredient names
COMMON_ALLERGENS = {
    "Milk": ["milk", "butter", "cheese", "cream", "yogurt"],
    "Eggs": ["egg", "eggs", "mayonnaise"],
    "Fish": ["fish", "salmon", "tuna", "cod"],
    "Crustacean shellfish": ["shrimp", "crab", "lobster", "prawn"],
    "Tree nuts": ["almond", "walnut", "cashew", "pistachio", "pecan"],
    "Peanuts": ["peanut", "peanuts"],
    "Wheat": ["wheat", "flour", "breadcrumbs"],
    "Soy": ["soy", "soybean", "tofu", "soy sauce"],
    "Sesame": ["sesame", "tahini"]
}

# Religious and dietary restrictions
DIETARY_RESTRICTIONS = {
    "Pork": ["pork", "bacon", "ham", "prosciutto"],
    "Beef": ["beef", "steak", "veal"],
    "Alcohol": ["wine", "beer", "rum", "vodka", "brandy"],
    "Gelatin": ["gelatin"],
    "Meat": ["chicken", "beef", "pork", "lamb", "turkey"],
    "Dairy": ["milk", "butter", "cheese", "cream", "yogurt"],
    "Gluten": ["wheat", "barley", "rye", "flour"],
    "Shellfish": ["shrimp", "crab", "lobster", "prawn"]
}


def read_recipe():
    """Read recipe text from recipe.txt."""
    try:
        with open("recipe.txt", "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "Recipe file not found. Please create recipe.txt."


def find_matches(recipe, ingredient_list):
    """Find ingredient keywords in recipe text."""
    matches = []

    for ingredient in ingredient_list:
        pattern = r"\b" + re.escape(ingredient) + r"\b"

        if re.search(pattern, recipe, re.IGNORECASE):
            matches.append(ingredient)

    return matches


@app.route("/")
def index():
    recipe = read_recipe()
    return render_template("index.html", recipe=recipe)


@app.route("/check", methods=["POST"])
def check_recipe():
    recipe = read_recipe()

    # Get restrictions selected by the user
    selected_restrictions = request.form.getlist("restrictions")

    allergen_results = {}
    dietary_results = {}

    # Automatically check all common allergens
    for allergen, ingredients in COMMON_ALLERGENS.items():
        matches = find_matches(recipe, ingredients)

        if matches:
            allergen_results[allergen] = matches

    # Check only the dietary restrictions selected by the user
    for restriction in selected_restrictions:
        ingredients = DIETARY_RESTRICTIONS.get(restriction, [])
        matches = find_matches(recipe, ingredients)

        if matches:
            dietary_results[restriction] = matches

    return render_template(
        "results.html",
        recipe=recipe,
        allergen_results=allergen_results,
        dietary_results=dietary_results,
        selected_restrictions=selected_restrictions
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
