from flask import Flask, render_template, request
from fitness_logic import analyze_fitness
from diet_logic import generate_diet_plan

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():

    # Basic body inputs
    weight = float(request.form.get("weight"))
    height = float(request.form.get("height"))
    age = int(request.form.get("age"))
    gender = request.form.get("gender")
    activity_level = float(request.form.get("activity_level"))

    body_fat = float(request.form.get("body_fat"))
    muscle = float(request.form.get("muscle"))
    goal = request.form.get("goal")
    fat_area = request.form.get("fat_area", "balanced")

    ingredients = request.form.get("ingredients").split(",")

    # Exercise Recommendation
    workout, explanation = analyze_fitness(
        body_fat,
        muscle,
        goal,
        fat_area
    )

    # Diet Recommendation
    diet_summary, recipe = generate_diet_plan(
        weight,
        height,
        age,
        gender,
        activity_level,
        goal,
        ingredients
    )

    return render_template(
        "result.html",
        workout=workout,
        explanation=explanation,
        diet=diet_summary,
        recipe=recipe
    )


if __name__ == "__main__":
    app.run(debug=True)