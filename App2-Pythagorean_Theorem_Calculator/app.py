
from flask import Flask, render_template, request
import math

app = Flask(__name__)


# -----------------------------------------
# HOME PAGE
# -----------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


# -----------------------------------------
# TRIANGLE CALCULATOR
# -----------------------------------------

@app.route("/calculator", methods=["GET", "POST"])
def calculator():

    result = None
    error = None

    if request.method == "POST":

        try:

            method = request.form.get("method")

            # ---------------------------------
            # 1. PYTHAGOREAN THEOREM
            # ---------------------------------

            if method == "pythagorean":

                a = request.form.get("side_a", type=float)
                b = request.form.get("side_b", type=float)
                c = request.form.get("side_c", type=float)

                sides = [a, b, c]

                if any(x is not None and x <= 0 for x in sides):
                    raise ValueError("Side lengths must be positive.")

                known = [x for x in sides if x is not None]

                if len(known) != 2:
                    raise ValueError(
                        "Please enter exactly two known sides."
                    )

                if a is not None and b is not None:

                    c = math.sqrt(a**2 + b**2)

                    result = f"Hypotenuse (C) = {c:.2f}"

                elif a is not None and c is not None:

                    if c <= a:
                        raise ValueError(
                            "Hypotenuse must be longer than side A."
                        )

                    b = math.sqrt(c**2 - a**2)

                    result = f"Missing side B = {b:.2f}"

                elif b is not None and c is not None:

                    if c <= b:
                        raise ValueError(
                            "Hypotenuse must be longer than side B."
                        )

                    a = math.sqrt(c**2 - b**2)

                    result = f"Missing side A = {a:.2f}"

            # ---------------------------------
            # 2. TRIGONOMETRY - MISSING SIDE
            # ---------------------------------

            elif method == "trig_side":

                known_side = request.form.get("known_side")

                side_value = request.form.get(
                    "side_value", type=float
                )

                angle = request.form.get("angle", type=float)

                missing_side = request.form.get("missing_side")

                if side_value is None or angle is None:
                    raise ValueError("Enter a side and an angle.")

                if side_value <= 0:
                    raise ValueError("Side length must be positive.")

                if not 0 < angle < 90:
                    raise ValueError(
                        "Angle must be between 0 and 90 degrees."
                    )

                if known_side == missing_side:
                    raise ValueError(
                        "Known side and missing side must be different."
                    )

                radians = math.radians(angle)

                # Convert known side into opposite, adjacent,
                # and hypotenuse relationships.

                if known_side == "opposite":

                    opposite = side_value

                    if missing_side == "adjacent":
                        answer = opposite / math.tan(radians)

                    elif missing_side == "hypotenuse":
                        answer = opposite / math.sin(radians)

                elif known_side == "adjacent":

                    adjacent = side_value

                    if missing_side == "opposite":
                        answer = adjacent * math.tan(radians)

                    elif missing_side == "hypotenuse":
                        answer = adjacent / math.cos(radians)

                elif known_side == "hypotenuse":

                    hypotenuse = side_value

                    if missing_side == "opposite":
                        answer = hypotenuse * math.sin(radians)

                    elif missing_side == "adjacent":
                        answer = hypotenuse * math.cos(radians)

                else:
                    raise ValueError("Invalid known side.")

                result = (
                    f"Missing {missing_side.capitalize()} side "
                    f"= {answer:.2f}"
                )

            # ---------------------------------
            # 3. TRIGONOMETRY - MISSING ANGLE
            # ---------------------------------

            elif method == "trig_angle":

                numerator_side = request.form.get(
                    "angle_numerator"
                )

                denominator_side = request.form.get(
                    "angle_denominator"
                )

                numerator = request.form.get(
                    "numerator_value", type=float
                )

                denominator = request.form.get(
                    "denominator_value", type=float
                )

                if numerator is None or denominator is None:
                    raise ValueError(
                        "Enter both known side lengths."
                    )

                if numerator <= 0 or denominator <= 0:
                    raise ValueError(
                        "Side lengths must be positive."
                    )

                if numerator_side == denominator_side:
                    raise ValueError(
                        "Select two different side types."
                    )

                # SOH: sin(angle) = opposite / hypotenuse
                if (numerator_side == "opposite"
                        and denominator_side == "hypotenuse"):

                    ratio = numerator / denominator

                    if ratio > 1:
                        raise ValueError(
                            "Opposite side cannot exceed hypotenuse."
                        )

                    answer = math.degrees(math.asin(ratio))

                # CAH: cos(angle) = adjacent / hypotenuse
                elif (numerator_side == "adjacent"
                        and denominator_side == "hypotenuse"):

                    ratio = numerator / denominator

                    if ratio > 1:
                        raise ValueError(
                            "Adjacent side cannot exceed hypotenuse."
                        )

                    answer = math.degrees(math.acos(ratio))

                # TOA: tan(angle) = opposite / adjacent
                elif (numerator_side == "opposite"
                        and denominator_side == "adjacent"):

                    answer = math.degrees(
                        math.atan(numerator / denominator)
                    )

                else:
                    raise ValueError(
                        "Use opposite/hypotenuse, "
                        "adjacent/hypotenuse, or opposite/adjacent."
                    )

                result = f"Missing angle = {answer:.2f} degrees"

            # ---------------------------------
            # 4. TRIANGLE ANGLE SUM
            # ---------------------------------

            elif method == "angle":

                angle_a = request.form.get(
                    "angle_a", type=float
                )

                angle_b = request.form.get(
                    "angle_b", type=float
                )

                if angle_a is None or angle_b is None:
                    raise ValueError(
                        "Please enter both known angles."
                    )

                if angle_a <= 0 or angle_b <= 0:
                    raise ValueError(
                        "Angles must be greater than zero."
                    )

                if angle_a + angle_b >= 180:
                    raise ValueError(
                        "The two angles must add up to less than 180."
                    )

                angle_c = 180 - angle_a - angle_b

                result = f"Missing angle C = {angle_c:.2f} degrees"

            else:

                raise ValueError(
                    "Please select a calculation method."
                )

        except (ValueError, TypeError, OverflowError) as e:

            error = str(e)

    return render_template(
        "calculator.html",
        result=result,
        error=error
    )


# -----------------------------------------
# ABOUT PAGE
# -----------------------------------------

@app.route("/about")
def about():

    return render_template("about.html")


# -----------------------------------------
# RUN FLASK APPLICATION
# -----------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
