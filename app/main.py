from fastapi import FastAPI

app = FastAPI(
    title="Call manager",
    description="API Manager to create, update and close calls.",
    version="v1"
)

app.get("/health")
def health_check():
    return {"status": "OK"}