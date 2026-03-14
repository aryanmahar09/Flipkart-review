from flask import Flask, request, render_template, jsonify
import joblib

app = Flask(__name__)

# Load model and vectorizer
model = joblib.load("flipkart-review.pkl")
vectorizer = joblib.load("vectorizer.pkl")


@app.route("/")
def home():
    return render_template("index.html")


# Contact Page Route
@app.route("/contect")
def contact():
    return render_template("contect.html")


@app.route("/predict", methods=["POST"])
def predict():

    review = request.form["review"]

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)[0]

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)