from flask import Flask
import emoji


app = Flask(__name__)


@app.route('/')
def home():
    return print(emoji.emojize('Hello, Flask!:thumbs up:'))


