from fastapi import FastAPI

app = FastAPI()


@app.get("/api/")
def root():
    return {"message": "CerVer Base"}


@app.get("/api/me")
def me():
    return {
        "data": {
            "name": "John Doe",
            "is_active": True,
            "docs": [],
            "role": None,
        }
    }
