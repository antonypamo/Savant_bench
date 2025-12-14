import time
from typing import Any, Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from savant_core.judge import judge_payload

app = FastAPI(title='Savant RRF API', version='0.1.0')

class JudgeIn(BaseModel):
    prompt: str = Field(..., min_length=1)
    answer: str = Field(..., min_length=1)

@app.get('/')
def root():
    return {'name': 'Savant RRF API', 'status': 'ok', 'time': time.time()}

@app.get('/health')
def health():
    return {'ok': True}

@app.post('/judge')
def judge(inp: JudgeIn) -> Dict[str, Any]:
    try:
        return judge_payload(prompt=inp.prompt, answer=inp.answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
