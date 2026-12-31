from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import hashlib, hmac, json, os
from urllib.parse import parse_qsl
import db

app = FastAPI()
db.init()
app.mount("/static", StaticFiles(directory="static"), name="static")

BOT_TOKEN = os.getenv("BOT_TOKEN")

def verify_init_data(init_data: str) -> int:
    params = dict(parse_qsl(init_data))
    check_hash = params.pop("hash", None)
    if not check_hash:
        raise HTTPException(401, "no hash")
    data_check = "\n".join(f"{k}={v}" for k, v in sorted(params.items()))
    secret = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    calc = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(calc, check_hash):
        raise HTTPException(401, "bad signature")
    user = json.loads(params["user"])
    return user["id"]

@app.get("/")
def index():
    return FileResponse("static/index.html")

@app.post("/api/state")
async def state(request: Request):
    body = await request.json()
    uid = verify_init_data(body["initData"])
    return db.tick(uid)

@app.post("/api/action")
async def action(request: Request):
    body = await request.json()
    uid = verify_init_data(body["initData"])
    p = db.tick(uid)
    act = body["action"]
    if act == "heal":
        if p["patients"] == 0 or p["meds"] < 1: return p
        db.update_player(uid, patients=p["patients"]-1, meds=p["meds"]-1, money=p["money"]+10)
    elif act == "buy_meds":
        if p["money"] < 20: return p
        db.update_player(uid, money=p["money"]-20, meds=p["meds"]+10)
    elif act == "expand":
        if p["money"] < 100: return p
        db.update_player(uid, money=p["money"]-100, beds=p["beds"]+5)
    return db.get_player(uid)
