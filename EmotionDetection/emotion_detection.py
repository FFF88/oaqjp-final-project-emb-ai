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

    empty_result = {
        "anger": None, "disgust": None, "fear": None,
        "joy": None, "sadness": None, "dominant_emotion": None,
    }

    if not text_to_analyze or not text_to_analyze.strip():
        return empty_result

    payload = { "raw_document": { "text": text_to_analyze } }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
    except requests.exceptions.RequestException:
        return empty_result

    if response.status_code == 200:
        try:
            result = response.json()
            emotion = result["emotionPredictions"][0]["emotion"]
            anger_score = emotion["anger"]
            disgust_score = emotion["disgust"]
            fear_score = emotion["fear"]
            joy_score = emotion["joy"]
            sadness_score = emotion["sadness"]
        except (KeyError, IndexError, ValueError):
            return empty_result

        emotions = {
            "anger": anger_score, 
            "disgust": disgust_score, 
            "fear": fear_score, 
            "joy": joy_score, 
            "sadness": sadness_score
            }

        dominant_emotion = ""
        highest_score = float("-inf")

        for single_emotion, score in emotions.items():
            if score > highest_score:
                highest_score = score
                dominant_emotion = single_emotion

        emotions["dominant_emotion"] = dominant_emotion
        result = emotions

    else:
        result = empty_result

    return result
