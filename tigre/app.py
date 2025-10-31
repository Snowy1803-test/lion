from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Flask installé et projet tigre créé avec succès!'

if __name__ == '__main__':
    app.run(debug=True)
