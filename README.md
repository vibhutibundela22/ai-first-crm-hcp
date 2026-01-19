# 🚀 AI-First CRM – HCP Interaction Module  
**LangGraph-Powered | Life Sciences | Agent-Driven CRM**

## Overview  
This project implements an **AI-first CRM module** for **Healthcare Professional (HCP)** interaction logging, designed for **Life Sciences field representatives**. Interactions can be logged using **natural language or structured input**, while an **AI agent built with LangGraph** manages the entire workflow.

## Tech Stack  
- **Frontend:** React + Redux (Google Inter)  
- **Backend:** FastAPI (Python)  
- **AI Agent Framework:** LangGraph (StateGraph)  
- **LLM:** Groq `gemma2-9b-it`  
- **Database:** PostgreSQL / MySQL  

## Architecture  
React UI → FastAPI → LangGraph AI Agent → Groq LLM → SQL Database
Raw Interaction Text
→ Summarize Interaction
→ Compliance Validation
→ Log Interaction
→ END

## LangGraph Tools  
- **Log Interaction** – Persist structured CRM data  
- **Edit Interaction** – Update existing interactions  
- **Summarize Interaction** – Convert free text into CRM-ready summaries  
- **Suggest Follow-Up** – Recommend next sales actions  
- **Compliance Validation** – Ensure medical and regulatory safety  

## API Example  
**POST** `/interactions/chat`
json
{
  "message": "Met Dr. Rao, discussed diabetes portfolio, follow-up next month"
}
Key Highlights

True AI-first CRM architecture

Real LangGraph StateGraph agent implementation

LLM used as business logic, not a UI feature

Designed for regulated Life Sciences workflows

uvicorn app.main:app --reload
npm install && npm start
