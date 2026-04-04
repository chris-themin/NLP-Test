"""
This module runs the Flask server for the Emotion Detection application.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_detector():
    """
    This route handles emotion detection for the given text input.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    response = emotion_detector(text_to_analyze)

    if response is None or response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    label = response['dominant_emotion']
    score = response[label]

    return (
        f"The given text has been identified as {label} with a score of {score}."
    )


@app.route("/")
def render_index_page():
    """
    This route renders the home page.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
