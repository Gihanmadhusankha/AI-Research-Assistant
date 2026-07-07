from fastapi import FastAPI
from pydantic import BaseModel
from app.agents.research_agent import research_agent

app=FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.post("/ask")
async def ask_agent(request: QueryRequest):
    input_data={"messages":[("user", request.query)],"remaining_steps":3}
    response=research_agent.invoke(input_data)
    final_response=response.get("messages", [""])[-1]
    return {"response": final_response}