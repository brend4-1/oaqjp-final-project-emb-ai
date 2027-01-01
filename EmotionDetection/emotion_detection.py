import json
import requests

def emotion_detector(text_to_analyze):
    emotions = ['anger', 'disgust', 'fear', 'joy', 'sadness']
    empty_result = {emotion: None for emotion in emotions}
    empty_result['dominant_emotion'] = None

    if not text_to_analyze.strip():
        return empty_result

    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=payload, headers=headers, timeout=30)

    if response.status_code == 400:
        return empty_result

    scores = json.loads(response.text)['emotionPredictions'][0]['emotion']
    result = {emotion: scores[emotion] for emotion in emotions}
    result['dominant_emotion'] = max(emotions, key=lambda e: scores[e])
    return result
