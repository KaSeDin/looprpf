from fastapi import FastAPI

app = FastAPI(title="LoopRPF Backend")

@app.get("/health")
def health_check():
    return {"status":"ok"}



