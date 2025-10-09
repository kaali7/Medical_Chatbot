
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Annotated


# for model
# from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

#here api load
import os
os.environ['GOOGLE_API_KEY'] = 'AIzaSyDmn82uNMkwZLsrd6GeOPGq11t5pYFrbSA'

MODEL_VERSION = '1.0.0'

class User_Input_Model(BaseModel):
    token: str | None = Field( default='user123token', title="The token of user")
    question: str = Field(default='Hey! Maya', title='Question of User')

class Medical_ChatBot_Model():

    def __init__(self):
        # here is path or directory fiass directory
        self.path = 'F:/ml_learn/nlp_learn/backend/faiss_index'
        self.embbedding_model = 'all-MiniLM-L6-v2'
        self.chatboat_model = 'gemini-2.0-flash'

        # here we loading the huggingfaceembeddings model
        self.embeddings = HuggingFaceEmbeddings(model_name=self.embbedding_model)

        # here we are connecting faiss vector database
        self.vector_db = FAISS.load_local(
            self.path, 
            self.embeddings, 
            allow_dangerous_deserialization=True
        )

        # create retrivere or laoding vector database by using fiass connection
        self.retriever = self.vector_db.as_retriever(search_kwargs={"k": 3})

        # setup the model 
        self.llm = ChatGoogleGenerativeAI(
            model = self.chatboat_model,
            temperature=0.1,
            max_output_tokens = 1000,
            top_p=0.8,
            top_k=40
        )

        # create Q AND A chain 
        self.maya_chatbot = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=self.retriever,
            return_source_documents=True
        )

    def ask_question_to_maya(self, question, token):
        # ans = self.maya_chatbot(question)
        ans = self.maya_chatbot.invoke({"query": question})
        return {
            'token':token,
            'question':question,
            'answer':ans['result']
            }
    
     
# Initialize FastAPI app and chatbot
app = FastAPI(title="Medical Chatbot API", version=MODEL_VERSION)
maya_chatbot = Medical_ChatBot_Model()  # create instance


@app.get("/")
def home_chat():
    return {'Message':'WelCome to Medical Chatbot'}

@app.get("/health")
def home_chat():
    return {
        'Model Name':"Medical_Chat",
        'Model Version':MODEL_VERSION,
    }

@app.post('/chat')
def medical_chatbot(question:User_Input_Model):
    return maya_chatbot.ask_question_to_maya(
        question=question.question,
        token=question.token
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
