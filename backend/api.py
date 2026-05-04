
from fastapi import FastAPI
from pydantic import BaseModel

from backend.core.routing_engine import route_post_to_bots
from backend.core.langgraph_flow import build_graph
from backend.core.rag_engine import generate_defense_reply

app = FastAPI()
graph = build_graph()

class Post(BaseModel):
    content: str

class Generate(BaseModel):
    persona: str

class Defend(BaseModel):
    persona: str
    parent: str
    history: str
    reply: str

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/route")
def route(post: Post):
    return route_post_to_bots(post.content)

@app.post("/generate")
def generate(data: Generate):
    return graph.invoke({"persona": data.persona})["output"]

@app.post("/defend")
def defend(data: Defend):
    return generate_defense_reply(
        data.persona,
        data.parent,
        data.history,
        data.reply
    )
