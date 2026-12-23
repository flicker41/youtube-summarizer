from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_core import build_rag_chain,ask_question,extract_video_id

app=FastAPI(title="Your video summarizer")

chains_cache={}

class LoadVideoRequest(BaseModel):
    url_or_id: str

class AskRequest(BaseModel):
    video_id:str
    question:str

@app.get("/")
def home():
    return {"message":"starting....."}

@app.post("/load-video")
def load_video(req: LoadVideoRequest):
    try:
        video_id=extract_video_id(req.url_or_id)

        if video_id not in chains_cache:
            chains_cache[video_id]=build_rag_chain(video_id)

        return {
            "status":"success",
            "video_id":video_id,
            "message":"video successfully processed"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/ask')
def ask(req: AskRequest):
    video_id=extract_video_id(req.video_id)

    if video_id not in chains_cache:
        raise HTTPException(
            status_code=404,
            detail="first load video from /load-video"
        )
    try:
        answer=ask_question(chains_cache[video_id],req.question)
        return{
            "video_id":video_id,
            "question": req.question,
            "answer":answer
        }
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
