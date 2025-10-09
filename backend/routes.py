
from fastapi import APIRouter

# routes model
from routes_model import Medical_ChatBot_Model

# schemas model
from schemas import User_Input_Model

chat_router = APIRouter(
    tags=['Chat']
)

maya_chatbot = Medical_ChatBot_Model()  # create instance

@chat_router.post('/chat')
def medical_chatbot(question:User_Input_Model):
    return maya_chatbot.ask_question_to_maya(
        question=question.question,
        token=question.token
    )


