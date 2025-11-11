# IPL Analysis Chatbot 🏏

An AI-powered FastAPI app that lets you chat with your dataset using natural language.  
Powered by **Gemini (Google Generative AI)** and **pandas**.

## 🚀 Features
- Chat-style interface (like ChatGPT)
- Natural language to Python Pandas queries
- Auto execution of code on your dataset
- Fullscreen responsive UI with TailwindCSS

## 🖥️ Run Locally

```bash
pip install -r requirements.txt
set GOOGLE_API_KEY=your_api_key_here   # or export on macOS/Linux
uvicorn main:app --reload
