# for chatboat model  making modules
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

#here api load
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

MODEL_VERSION = '1.0.0'


class Medical_ChatBot_Model():

    def __init__(self):
        # here is path or directory fiass directory
        self.path = 'F:/ml_learn/nlp_learn/backend/faiss_index'
        self.embbedding_model = 'all-MiniLM-L6-v2'
        self.chatboat_model = 'gemini-2.0-flash'
        self.google_api_key = os.getenv("GOOGLE_API_KEY")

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
            top_k=40,
            api_key=self.google_api_key 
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
    

