import fastapi
from fastapi.responses import HTMLResponse
import uvicorn

app = fastapi.FastAPI()

@app.get("/", response_class=HTMLResponse)
async def homepage():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Match-Maker</title>
    </head>
    <body>
        <h1>Welcome to Match-Maker</h1>
        <p>Real-Time matchmaking service with a live leaderboard</p>

        <ul>
            <li><a href="/demo"> Try the live DEMO</a></li>
            <li><a href="https://github.com/ghost-calling/matchmaker-api"> Visit source on GitHub</a></li>
        </ul>
    </body>
    </html>"""

@app.get("/demo")
async def get_demo():
    return {
        "game_name" : "Modern Combat" ,
        "leaderboard" : [
            {
                "position" : 1 ,
                "name": "Johny" ,
                "highscore" : 1000 ,
                "speciality" : "grenade"
            },
            {
                "position" : 2 ,
                "name": "Jane" ,
                "highscore" : 950 ,
                "speciality" : "sniper"
            },
            {
                "position" : 3 ,
                "name": "Casey" ,
                "highscore" : 900 ,
                "speciality" : "assault rifle"
            },
        ],

    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)