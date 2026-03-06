# Medical AI Chatbot (Maya)

![Project Screenshot](image.png)

## 1. Project Overview
The **Medical AI Chatbot**, powered by **Maya**, is a compassionate and intelligent health companion designed to provide evidence-based medical information. Using Retrieval-Augmented Generation (RAG), Maya answers medical-related questions with high accuracy and empathy, specialized in health and wellness topics.

### Key Features
- **Conversational Medical Assistant**: Natural language interactions with a patient-first approach.
- **AI-Powered Response Generation**: Utilizes Google Gemini 2.0 Flash for high-quality answers.
- **Medical Knowledge Retrieval**: RAG-based search from a specialized medical database using FAISS.
- **Real-Time Chat Interface**: A modern, responsive UI built for seamless interaction.
- **Chat History**: Keeps track of previous conversations to provide contextual answers.

---

## 2. System Architecture
The project follows a modern client-server architecture with a clear separation between the UI and the intelligent backend logic.

### Interaction Flow
1. **Frontend User Interface**: A Next.js application that collects user questions.
2. **Backend API Server**: A FastAPI server that handles requests and interacts with the ML system.
3. **Machine Learning / RAG Pipeline**: LangChain-based system that processes queries and retrieves context.
4. **Vector Database**: FAISS index containing medical knowledge embeddings.
5. **External AI Models**: Integration with Google Gemini for final response synthesis.

### High-Level Data Flow
**User** → **Frontend** → **Backend API** → **ML Model / Retrieval** → **Response** → **Frontend**

---

## 3. Technology Stack

### Frontend
- **Framework**: [Next.js](https://nextjs.org/) (App Router, TypeScript)
- **Styling Tools**: Tailwind CSS, Radix UI for premium components.
- **Icons**: [Lucide React](https://lucide.dev/)
- **API Communication**: Standard Fetch API for backend interaction.

### Backend
- **API Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Server Runtime**: Uvicorn
- **Environment Management**: `python-dotenv` for API keys and configurations.

### Machine Learning
- **NLP Libraries**: LangChain, HuggingFace Transformers.
- **Embedding Model**: `all-MiniLM-L6-v2` (HuggingFace)
- **Vector Database**: [FAISS](https://github.com/facebookresearch/faiss)
- **LLM Integration**: Google Gemini 2.0 Flash

---

## 4. Repository Structure

```text
medical-chatbot/
 ├── frontend/               # Next.js Frontend application
 │   ├── app/                # Next.js App Router (pages and layouts)
 │   ├── components/         # Reusable UI components (Shadcn UI based)
 │   ├── hooks/              # Custom React hooks
 │   ├── lib/                # Utility functions
 │   └── styles/             # Global CSS and Tailwind configurations
 ├── backend/                # FastAPI Backend server
 │   ├── data/               # Persistent storage for chat history
 │   ├── faiss_index/        # Vector database files for medical knowledge
 │   ├── main.py             # Server entry point
 │   ├── routes.py           # API endpoint definitions
 │   ├── routes_model.py     # Core ML logic and LangChain setup
 │   └── schemas.py          # Pydantic models for API validation
 ├── ml/                      # Machine Learning research and testing
 │   ├── chatboat.ipynb      # Model development and testing notebook
 │   └── test.ipynb          # Utility scripts and experiments
 ├── requirement.txt         # Backend Python dependencies
 └── image.png               # Project screenshot
```

---

## 5. Frontend Documentation
The frontend is a highly interactive, responsive chat interface designed for a premium user experience.

- **UI Architecture**: Component-based architecture using React and Radix UI.
- **Chat Interface**: Custom-built `ChatBubble` and `TypingIndicator` components provide a lifelike conversational feel.
- **API Communication**: Uses centralized logic in `page.tsx` to communicate with the FastAPI backend at `localhost:8000/chat`.
- **User Interaction**: Users enter queries, receive immediate visual feedback (typing indicators), and see responses rendered in a clean, professional layout.

---

## 6. Backend Documentation
The backend serves as the bridge between the user interface and the medical knowledge base.

- **API Architecture**: RESTful API design using FastAPI.
- **Request Handling**: Validates incoming queries using Pydantic schemas.
- **Integration**: Dynamically loads the `Medical_ChatBot_Model` which encapsulates all AI logic.
- **Data Processing**: Handles chat history persistence in `data/history.json`.

---

## 7. Machine Learning System
Maya's intelligence is built on a sophisticated RAG pipeline.

- **NLP Techniques**: Tokenization and semantic search using pre-trained sentence transformers.
- **Embedding Generation**: Uses `all-MiniLM-L6-v2` to convert text into high-dimensional vectors.
- **Vector Search**: Performs highly efficient similarity searches in FAISS to find the most relevant medical context.
- **Retrieval-Augmented Generation (RAG)**: Combines retrieved medical documents with the user's question and past history to create a prompt for the LLM.
- **LLM Integration**: Deep integration with Google's Gemini-2.0-flash to generate compassionate and accurate medical advice.

---

## 8. Chat Workflow

1. **User sends medical question**  
   ↓  
2. **Frontend sends POST request to `/chat`**  
   ↓  
3. **Backend receives query and loads chat history**  
   ↓  
4. **Query is converted into vector embeddings**  
   ↓  
5. **Relevant medical context retrieved from FAISS database**  
   ↓  
6. **Gemini LLM processes context + history + question**  
   ↓  
7. **AI generates a compassionate, professional response**  
   ↓  
8. **Backend saves interaction and returns response**  
   ↓  
9. **Frontend displays Maya's reply with smooth animations**

---

## 9. API Documentation

### Endpoints

| Endpoint Path | Method | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Home endpoint (Welcome message). |
| `/health` | `GET` | Returns version and health status of the model. |
| `/chat` | `POST` | Primary chatbot interface for medical queries. |
| `/history` | `GET` | Retrieves recent chat history for the user session. |

### Example Request (`/chat`)
```json
{
  "token": "user_unique_id",
  "question": "What are the common symptoms of a cold?"
}
```

### Example Response (`/chat`)
```json
{
  "token": "user_unique_id",
  "question": "What are the common symptoms of a cold?",
  "answer": "Common symptoms of a cold typically include a runny or stuffy nose, sneezing, a sore throat, and a mild cough...",
  "timestamp": "2026-03-06 21:55:00"
}
```

---

## 10. Environment Setup

### Required Software
- Python 3.9+
- Node.js 18+ (for Frontend)
- Google Gemini API Key

### Installation Steps

1. **Backend Setup**:
   ```bash
   cd backend
   pip install -r ../requirement.txt
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   ```

3. **Environment Variables**:
   Create a `.env` file in the `backend/` folder:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

### Running the Project

- **Start Backend**:
  ```bash
  cd backend
  python main.py
  ```

- **Start Frontend**:
  ```bash
  cd frontend
  npm run dev
  ```
  Access the app at `http://localhost:3000`.

---

## 11. Model and Data Information
- **Medical Datasets**: The system utilizes curated medical datasets processed into the FAISS index for evidence-based retrieval.
- **Model Training**: The system uses a retrieval-based approach rather than fine-tuning, allowing for real-time updates to the knowledge base without retraining.
- **Evaluation**: The Gemini-2.0-flash model is selected for its high reasoning capabilities and accuracy in medical context synthesis.

---

## 12. Security and Limitations

> [!WARNING]
> **Medical Disclaimer**: This AI chatbot is intended for educational and informational purposes only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

- **Data Privacy**: Conversation history is stored locally in the `backend/data` directory for session persistence.
- **AI Limitations**: While Maya is specialized for medical topics, hallucinations are possible. Always verify critical information with healthcare professionals.
