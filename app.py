from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🎮 GAME ZONE 🎮</h1>
    <h2>Welcome to my Gaming Website</h2>
    <p>Games will be added here soon!</p>
    """

if __name__ == "__main__":
    app.run(debug=True)