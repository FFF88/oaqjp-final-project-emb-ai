import requests, json

def emotion_detector(text_to_analyze):
    URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    if text_to_analyze.strip() != "":
        input = { "raw_document": { "text": text_to_analyze } }
    else:
        result = {"error code": "Please input text"}
        return result

    response = requests.post(
        URL,
        headers = headers,
        json = input,
        timeout = 10
    )

    if response.status_code == 200:
        result = response.json()
    else:
        result = {"error code": "Server error"}

    return result