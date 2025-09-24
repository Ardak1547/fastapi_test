from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/get_person", tags=["get_person"])
async def get_person():
    return {"All" : "success", "Bool" : True}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port = 8000)

