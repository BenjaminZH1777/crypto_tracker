from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import httpx
import json

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

COINGECKO_API = "https://api.coingecko.com/api/v3/simple/price"


def load_tokens():
    with open("data/tokens.json", "r") as f:
        return json.load(f)


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/prices")
async def get_prices():
    tokens = load_tokens()
    ids = ",".join(token["id"] for token in tokens)

    async with httpx.AsyncClient() as client:
        r = await client.get(COINGECKO_API, params={
            "ids": ids,
            "vs_currencies": "usd"
        })
        prices = r.json()

    # 添加盈亏信息
    for token in tokens:
        token_id = token["id"]
        current_price = prices.get(token_id, {}).get("usd", 0)
        token["current_price"] = current_price
        token["profit"] = (current_price - token["buy_price"]) * token["amount"]

    return tokens
