# Emotion Detector 🎭

A small Flask web app that reads a sentence and tells you how it feels: how much anger, disgust, fear, joy and sadness it contains, and which one is prevalent.

I built it as the final project of IBM's *Developing AI Applications with Python and Flask* course. It's a compact example of wrapping an external AI service in a clean Python module and putting a simple web UI on top.

I later improved it to handle API failures more gracefully and to encode user input correctly.

![Screenshot of the app](static/screenshot.jpeg)

## How it works

1. You type some text in the browser.
2. The page sends it to the Flask backend (`/emotionDetector`).
3. The backend calls IBM Watson's emotion model through my `EmotionDetection` package.
4. You get back the five scores and the dominant emotion.

Example:

> **Input:** I think I am having fun
> 
> **Output:** For the given statement, the system response is 'anger': 0.029103195, 'disgust': 0.0067921067, 'fear': 0.027528232, 'joy': 0.876574 and 'sadness': 0.06151191. The dominant emotion is joy.

## What's inside

```
EmotionDetection/   # the reusable package: emotion_detector() wraps the Watson call
templates/          # index.html (Bootstrap UI)
static/             # mywebscript.js (sends the request, shows the result)
test/               # unit tests
server.py           # Flask app: "/" for the UI, "/emotionDetector" for the analysis
```

## Run it yourself

```bash
git clone https://github.com/JustF-it/oaqjp-final-project-emb-ai.git
cd oaqjp-final-project-emb-ai
pip install -r requirements.txt
python server.py
```

Then open http://localhost:5000.

> **Notes:** the emotion model is served from an IBM Skills Network lab endpoint. Outside that environment it may be unreachable, and it could be retired at some point. The code and structure are the point of this repo, not a permanently live demo.

## Things I cared about

- **It doesn't fall over when the API does.** Timeouts, connection errors, bad responses and blank input all return the same empty result, and the UI shows a friendly "Invalid text" message instead of a server error.
- **Input is URL-encoded properly**, so text with `&`, `#` or `+` in it is analysed in full.
- **The Watson logic is separate from the web layer**, so `emotion_detector()` can be imported and used anywhere.

## Tests

Run from the project root:
```bash
python3 -m test.test_emotion_detection
```

The tests check the dominant emotion for one sentence per emotion. They call the live endpoint, so they need it to be reachable.

If you switch to a different emotion API, you'll also need to update the URL and response parsing in `EmotionDetection/emotion_detection.py`, and the expected results in the tests.

## License

Apache 2.0. See [LICENSE](LICENSE).
