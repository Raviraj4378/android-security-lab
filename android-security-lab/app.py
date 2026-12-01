
from flask import Flask, request
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    # Get the visitor's network IP address
    visitor_ip = request.headers.get(
        "CF-Connecting-IP",
        request.remote_addr
    )

    # Record the visit time
    timestamp = datetime.now().astimezone()

    # Display visit information in the server logs
    print("Visitor IP:", visitor_ip)
    print("Time:", timestamp)
    print("------------------------")

    # Display a transparent testing message
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Android Security Lab</title>
    </head>
    <body>
        <h1>Rajveer's Android Security Lab</h1>
        <p>This is an authorized testing page.</p>
        <p>Your network IP address is recorded for this demonstration.</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
