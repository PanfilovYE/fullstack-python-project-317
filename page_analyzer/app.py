from fastapi import FastAPI

from page_analyzer.settings import settings

app = FastAPI()


@app.get('/')
def index():
    return {'status': 'ok', 'has_secret': bool(settings.secret_key)}
