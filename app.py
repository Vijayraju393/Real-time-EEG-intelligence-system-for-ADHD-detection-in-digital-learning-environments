from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
rf_model = pickle.load(open("rf_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/predict", methods=["POST"])
def predict():

    # ----------- Get All 24 Inputs -----------

    age = int(request.form["age"])
    gender = int(request.form["gender"])
    study_duration = int(request.form["study_duration"])
    task_type = int(request.form["task_type"])
    task_difficulty = int(request.form["task_difficulty"])
    attention_level = int(request.form["attention_level"])
    engagement_level = int(request.form["engagement_level"])
    inattention_duration = int(request.form["inattention_duration"])
    eye_blink_rate = int(request.form["eye_blink_rate"])
    heart_rate = int(request.form["heart_rate"])
    eeg_alpha = float(request.form["eeg_alpha"])
    eeg_beta = float(request.form["eeg_beta"])
    eeg_theta = float(request.form["eeg_theta"])
    eeg_delta = float(request.form["eeg_delta"])
    reaction_time = float(request.form["reaction_time"])
    correct_responses = int(request.form["correct_responses"])
    incorrect_responses = int(request.form["incorrect_responses"])
    task_completion_time = int(request.form["task_completion_time"])
    break_frequency = int(request.form["break_frequency"])
    break_duration = int(request.form["break_duration"])
    motivation_level = int(request.form["motivation_level"])
    stress_level = int(request.form["stress_level"])
    environmental_factors = int(request.form["environmental_factors"])
    learning_style = int(request.form["learning_style"])

    # ----------- Feature Order MUST match training -----------

    features = np.array([[
        age,
        gender,
        study_duration,
        task_type,
        task_difficulty,
        attention_level,
        engagement_level,
        inattention_duration,
        eye_blink_rate,
        heart_rate,
        eeg_alpha,
        eeg_beta,
        eeg_theta,
        eeg_delta,
        reaction_time,
        correct_responses,
        incorrect_responses,
        task_completion_time,
        break_frequency,
        break_duration,
        motivation_level,
        stress_level,
        environmental_factors,
        learning_style
    ]])

    # ----------- Prediction -----------

    prediction = rf_model.predict(features)[0]

    # Adjust label mapping if needed
    if prediction == 0:
        result = "Engaged"
        color = "green"
    else:
        result = "Not Engaged"
        color = "red"

    return render_template("result.html", result=result, color=color)


if __name__ == "__main__":
    app.run(debug=True)   