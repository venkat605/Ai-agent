from fastapi import FastAPI

app = FastAPI(title="Question Paper API")


@app.get("/")
def home():
    return {"message": "Question Paper API is running"}