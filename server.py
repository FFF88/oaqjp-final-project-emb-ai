"""
Server-side python to handle the requests to EmotionDetection
"""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("Emotion Detection")

@app.route("/")
def home():
    """to handle the homepage"""
    return render_template("index.html")

@app.route("/emotionDetector" )
def emotion_detector_server():
    """to handle the requests"""
    text_to_analyze = request.args.get("textToAnalyze")

    if not text_to_analyze or not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    result = emotion_detector(text_to_analyze)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    sentence = (
    f"For the given statement, the system response is 'anger': {result['anger']}, "
    f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
    f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
    f"The dominant emotion is {result['dominant_emotion']}."
    )
    return sentence


if __name__ == "__main__":
    app.run(host = "0.0.0.0", port = 5000)
