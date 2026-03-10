from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World from Render.com!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
```

### Required `requirements.txt`:
```
Flask==3.0.0
gunicorn==21.2.0
