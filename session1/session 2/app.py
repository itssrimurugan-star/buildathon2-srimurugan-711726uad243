from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<title>BMI Calculator</title>
<body style="font-family: sans-serif; max-width: 420px; margin: 40px auto;">
  <h1>BMI Calculator</h1>
  <form method="post">
    <p><input name="name" placeholder="Your name" required></p>
    <p><input name="weight" type="number" step="0.1" placeholder="Weight (kg)" required></p>
    <p><input name="height" type="number" step="0.01" placeholder="Height (m)" required></p>
    <button type="submit">Calculate my BMI</button>
  </form>

  {% if result %}
    <hr>
    <p><b>{{ result.name }}</b>, your BMI is <b>{{ result.bmi }}</b>: {{ result.category }}</p>
    <p>Tip: {{ result.tip }}</p>
  {% endif %}
</body>
"""

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight", "Eat a little more healthy food."
    elif bmi < 25:
        return "Normal", "Great! Keep it up."
    elif bmi < 30:
        return "Overweight", "Try a 30-minute walk every day."
    else:
        return "Obese", "Talk to a doctor about a healthy plan."

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        name = request.form["name"]
        weight = float(request.form["weight"])
        height = float(request.form["height"])
        bmi = weight / (height ** 2)
        category, tip = get_category(bmi)
        result = {"name": name, "bmi": f"{bmi:.1f}", "category": category, "tip": tip}
    return render_template_string(PAGE, result=result)

if __name__ == "__main__":
    app.run(debug=True, port=8000)