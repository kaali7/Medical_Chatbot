
from fastapi import APIRouter

# routes model
from routes_model import Medical_ChatBot_Model

# schemas model
from schemas import User_Input_Model, Output_Model

chat_router = APIRouter(
    tags=['Chat']
)

maya_chatbot = Medical_ChatBot_Model()  # create instance

@chat_router.post('/chat', response_model=Output_Model)
def medical_chatbot(question:User_Input_Model):

    repsonse = maya_chatbot.ask_question_to_maya( question=question.question, token=question.token)

    data_store =  {
        'user':repsonse['question'],
        'maya':repsonse['answer'],
        'timestamp':repsonse['timestamp']
    }

    print(f"predict: {data_store}")

    # update history 
    maya_chatbot.save_chat_history(data_store)

    return repsonse

@chat_router.get('/history')
def medical_chatbot():
    load_history  = maya_chatbot.load_data()
    return load_history


