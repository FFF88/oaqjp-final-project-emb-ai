"""
Main module to detect emotions of given text
using watsonAI API
"""
import requests

def emotion_detector(text_to_analyze):
    """main function to analyze the emotion"""

    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    if not text_to_analyze or not text_to_analyze.strip():
        return {"error code": "Please input text"}

    payload = { "raw_document": { "text": text_to_analyze } }

    response = requests.post(
        url,
        headers = headers,
        json = payload,
        timeout = 10
    )

    if response.status_code == 200:
        result = response.json()
        anger_score = result["emotionPredictions"][0]["emotion"]["anger"]
        disgust_score = result["emotionPredictions"][0]["emotion"]["disgust"]
        fear_score = result["emotionPredictions"][0]["emotion"]["fear"]
        joy_score = result["emotionPredictions"][0]["emotion"]["joy"]
        sadness_score = result["emotionPredictions"][0]["emotion"]["sadness"]

        emotions = {
            "anger": anger_score, 
            "disgust": disgust_score, 
            "fear": fear_score, 
            "joy": joy_score, 
            "sadness": sadness_score
            }

        dominant_emotion = ""
        highest_score = float("-inf")

        for emotion, score in emotions.items():
            if score > highest_score:
                highest_score = score
                dominant_emotion = emotion

        emotions["dominant_emotion"] = dominant_emotion
        result = emotions

    elif response.status_code == 400:
        emotions = {
            "anger": None, 
            "disgust": None, 
            "fear": None, 
            "joy": None, 
            "sadness": None,
            "dominant_emotion": None
            }
        result = emotions

    else:
        result = {"error code": "Server error"}

    return result
