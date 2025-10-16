# for chatboat model  making modules
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

#here api load
from dotenv import load_dotenv
import os

# json database 
import json
from datetime import datetime

# Load environment variables from .env file
load_dotenv()

MODEL_VERSION = '1.0.0'


class Medical_ChatBot_Model():

    def __init__(self):
        # here is path or directory fiass directory
        self.path = 'F:/ml_learn/nlp_learn/backend/faiss_index'

        # basic model configuration 
        self.embbedding_model = 'all-MiniLM-L6-v2'
        self.chatboat_model = 'gemini-2.0-flash'
        self.google_api_key = os.getenv("GOOGLE_API_KEY")


        # data store
        self.data_store_history_path = "data/history.json"

        # connection to model
        self.connection_model = False
        self.maya_chatbot = None
        self.setup()

    def setup(self):
        try:
            # here we loading the huggingfaceembeddings model
            embeddings = HuggingFaceEmbeddings(model_name=self.embbedding_model)
            
            # here we are connecting faiss vector database
            vector_db = FAISS.load_local(
                self.path, 
                embeddings, 
                allow_dangerous_deserialization=True
            )

            # create retrivere or laoding vector database by using fiass connection
            retriever = vector_db.as_retriever(search_kwargs={"k": 3})
        
            # setup the model 
            llm = ChatGoogleGenerativeAI(
                model = self.chatboat_model,
                temperature=0.1,
                max_output_tokens = 1000,
                top_p=0.8,
                top_k=40,
                api_key=self.google_api_key 
                )
            
            # create Q AND A chain 
            self.maya_chatbot = RetrievalQA.from_chain_type(
                llm=llm,
                retriever=retriever,
                return_source_documents=True
            )

            self.connection_model = True
        except Exception as e:
            print(f"there is some issue to importing the model here\n {str(e)}")
            self.connection_model = False

    
    def ask_question_to_maya(self, question, token):
        # ans = self.maya_chatbot(question)
        ans = self.maya_chatbot.invoke({"query": question})
        return {
            'token':token,
            'question':question,
            'answer':ans['result'],
            'timestamp':str(datetime.now())
            }
    
    def load_data(self):
        with open(self.data_store_history_path, 'r') as file:
            json_load = json.load(file)
        return json_load

    def write_data(self, data):
        with open(self.data_store_history_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)


    def update_history(self, repsonse_model):

        data = self.load_data()
        data['history'].append(repsonse_model)
        self.write_data(data)

        
        
    

