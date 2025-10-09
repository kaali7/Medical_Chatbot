
from fastapi import FastAPI, HTTPException

# routes model
from routes_model import MODEL_VERSION
from routes import chat_router

     
# Initialize FastAPI app and chatbot
app = FastAPI(title="Medical Chatbot API", version=MODEL_VERSION)

@app.get("/", tags=['Home'])
def home_chat():
    return {'Message':'WelCome to Medical Chatbot'}

@app.get("/health", tags=['Health of Model'])
def home_chat():
    return {
        'Model Name':"Medical_Chat",
        'Model Version':MODEL_VERSION,
    }

app.include_router(chat_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
