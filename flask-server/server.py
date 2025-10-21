from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Flask server is running properly!"

@app.route('/member')
def member():
    return {"members": ["member1", "member2"]}

if __name__ == '__main__':
    app.run(debug=True)
