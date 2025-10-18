from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
import json
from datetime import datetime

load_dotenv()

class Medical_ChatBot_Model:
    def __init__(self):
        self.path = 'F:/ml_learn/nlp_learn/backend/faiss_index'
        self.embedding_model = 'all-MiniLM-L6-v2'
        self.chatbot_model = 'gemini-2.0-flash'
        self.google_api_key = 'AIzaSyDmn82uNMkwZLsrd6GeOPGq11t5pYFrbSA'
        self.data_store_history_path = "data/history.json"
        self.maya_chatbot = None
        self.connection_model = False
        self.setup()

    def setup(self):
        try:
            # Check if API key is available
            if not self.google_api_key:
                print("❌ GOOGLE_API_KEY not found")
                return

            print("🔧 Setting up embeddings...")
            # Load embeddings
            embeddings = HuggingFaceEmbeddings(model_name=self.embedding_model)

            print("🔧 Loading FAISS vector store...")
            # Connect FAISS vector DB
            vector_db = FAISS.load_local(
                self.path,
                embeddings,
                allow_dangerous_deserialization=True
            )
            retriever = vector_db.as_retriever(search_kwargs={"k": 3})

            print("🔧 Setting up Google Gemini LLM...")
            # Setup LLM with the working model
            llm = ChatGoogleGenerativeAI(
                model=self.chatbot_model,
                temperature=0.1,
                max_output_tokens=1000,
                google_api_key=self.google_api_key
            )

            # Test the LLM connection
            print("🔧 Testing LLM connection...")
            test_response = llm.invoke("Say 'Hello' in one word")
            print(f"✅ LLM test response: {test_response.content}")

            # Create prompt template
            prompt_template = ChatPromptTemplate.from_template("""
You are Maya, a compassionate AI medical assistant. 
You specialize in answering medical and health-related questions only.
If a user asks something non-medical, politely redirect them to medical topics.
Keep answers concise, evidence-based, and friendly.

Context: {context}

Question: {question}

Answer:""")

            # Setup RetrievalQA
            self.maya_chatbot = RetrievalQA.from_chain_type(
                llm=llm,
                retriever=retriever,
                return_source_documents=True,
                chain_type_kwargs={"prompt": prompt_template}
            )

            self.connection_model = True
            print("✅ Model setup successful")

        except Exception as e:
            print(f"❌ Error setting up model: {e}")
            self.connection_model = False

    def load_chat_history(self):
        """Load chat history from file with proper error handling"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.data_store_history_path), exist_ok=True)
            
            # Check if file exists
            if not os.path.exists(self.data_store_history_path):
                # Create file with proper structure
                initial_data = {"history": []}
                with open(self.data_store_history_path, 'w', encoding='utf-8') as file:
                    json.dump(initial_data, file, indent=4, ensure_ascii=False)
                return initial_data
            
            # Load existing file
            with open(self.data_store_history_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                
            # Ensure the data has the 'history' key
            if 'history' not in data:
                data['history'] = []
                # Fix the file structure
                with open(self.data_store_history_path, 'w', encoding='utf-8') as file:
                    json.dump(data, file, indent=4, ensure_ascii=False)
                    
            return data
            
        except Exception as e:
            print(f"❌ Error loading chat history: {e}")
            # Return default structure if anything goes wrong
            return {"history": []}

    def save_chat_history(self, data):
        """Save chat history to file"""
        try:
            # Ensure data has the correct structure
            # if 'history' not in data:
            #     data = {"history": data} if isinstance(data, list) else {"history": []}
                
            with open(self.data_store_history_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error saving chat history: {e}")

    def ask_question_to_maya(self, question, token):
        """
        Ask Maya a question and return response
        """
        if not self.connection_model:
            return {
                'token': token,
                'question': question,
                'answer': "Sorry, the model is not connected. Please check the setup.",
                'timestamp': str(datetime.now())
            }

        try:
            print(f"🤔 Processing question: {question}")
            
            # Get chat history for context
            history_data = self.load_chat_history()
            past_chats = history_data.get('history', [])[-5:]  # Safe access with get()
            
            print(f"📊 Loaded {len(past_chats)} previous messages")
            
            # Build context from history
            chat_context = ""
            for msg in past_chats:
                # Safe access to message fields
                user_question = msg.get('question', '')
                maya_answer = msg.get('answer', '')
                chat_context += f"User: {user_question}\nMaya: {maya_answer}\n"

            # Combine history with current question
            full_query = f"{chat_context}\nCurrent question: {question}"
            print(f"📝 Query with context length: {len(full_query)} characters")

            # Get response from model
            print("🔍 Querying model...")
            result = self.maya_chatbot({"query": full_query})
            
            answer = result['result'] if 'result' in result else str(result)
            print(f"📄 Answer received: {answer[:100]}...")

            # Create response model
            response = {
                'token': token,
                'question': question,
                'answer': answer,
                'timestamp': str(datetime.now())
            }

            # Update history
            history_data['history'].append(response)
            self.save_chat_history(history_data)

            return response

        except Exception as e:
            print(f"❌ Error in ask_question_to_maya: {e}")
            import traceback
            print(f"❌ Full traceback: {traceback.format_exc()}")
            
            return {
                'token': token,
                'question': question,
                'answer': f"Sorry, I encountered an error. Please try again.",
                'timestamp': str(datetime.now())
            }