# DigitalShield
### AI-Powered Digital Rights Assistant for Pakistani Internet Users

## Project Overview
DigitalShield is an AI-powered digital rights assistance platform designed to help Pakistani internet users understand online safety, digital rights, and cybercrime reporting.

It provides educational guidance about online harassment, identity theft, online scams, and personal information protection.

## Objectives
- Promote awareness of digital rights.
- Provide guidance about online harassment and cybercrime.
- Help users understand how to report cybercrime in Pakistan.
- Encourage safe internet practices.

## Key Features
- AI-powered digital rights assistant.
- Retrieval-Augmented Generation (RAG).
- Digital safety tips.
- Cybercrime reporting guide for Pakistan.
- Chat history during the active session.
- Knowledge-based responses.

## Technologies Used
- Python
- Streamlit
- Groq API
- Retrieval-Augmented Generation (RAG)
- FAISS
- NumPy
- Sentence Transformers (included in the project architecture; the current implementation uses a word-hashing workaround)

## Project Structure
- `app.py` – Main Streamlit application.
- `rag_pipeline.py` – RAG pipeline integration.
- `rag/` – Document ingestion, embeddings, retrieval and generation.
- `knowledge_base/` – Educational digital rights and safety documents.

## Cybercrime Reporting in Pakistan
Users can learn about official cybercrime reporting resources:

- NCCIA Website: https://www.nccia.gov.pk/
- Complaint Portal: https://complaint.nccia.gov.pk/
- Helpline: 1799

## Project Limitations
- The system is an educational prototype, not an official government service.
- Responses depend on the available knowledge base and AI generation.
- Chat history is maintained only during the active session.
- The current embedding workaround uses word hashing and has limited semantic understanding.

## Future Improvements
- Improve semantic search.
- Expand the knowledge base.
- Add multilingual support.
- Improve response accuracy and evaluation.
- Introduce secure persistent chat history.

## Disclaimer
DigitalShield provides general educational information and is not a substitute for professional legal advice or official cybercrime authorities.

## Developed As
Academic Project – AI-Powered Digital Rights Assistant
