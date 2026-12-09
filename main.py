import random
import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()
game = {"secret": random.randint(1, 100), "tries": 0}

class Guess(BaseModel):
    number: int

@app.get("/", response_class=HTMLResponse)
def index():
    return """
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <h2>Угадай число от 1 до 100</h2>
    <input id="n" type="number">
    <button onclick="go()">Угадать</button>
    <p id="r"></p>
    <script>
    async function go() {
        const res = await fetch("/guess", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({number: parseInt(n.value)})
        });
        const data = await res.json();
        r.textContent = data.message;
    }
    </script>
    """

@app.post("/guess")
def guess(g: Guess):
    game["tries"] += 1
    if g.number == game["secret"]:
        msg = f"Угадал за {game['tries']} попыток! Новая игра."
        game["secret"] = random.randint(1, 100)
        game["tries"] = 0
    elif g.number < game["secret"]:
        msg = "Больше"
    else:
        msg = "Меньше"
    return {"message": msg}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
