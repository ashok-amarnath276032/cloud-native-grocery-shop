from fastapi import FastAPI

app = FastAPI(title="Orders service")


@app.get("/health")
def health():
    return {"status": "ok", "service": "orders"}