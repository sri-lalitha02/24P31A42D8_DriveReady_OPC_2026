# Day 05 - One Person Company: AI Agents Workshop

## Project: Healthcare Assistant Chatbot using RAG

### Overview
This project focuses on building an AI-powered Healthcare Assistant Chatbot using Retrieval-Augmented Generation (RAG) and Groq. The chatbot extracts healthcare information from PDF documents, retrieves relevant information using FAISS vector search, and generates context-based responses using a Large Language Model (LLM).

### Objective
- Understand the concept of Retrieval-Augmented Generation (RAG).
- Extract text from PDF documents using PyMuPDF.
- Extract text from scanned PDFs using Tesseract OCR.
- Split extracted text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store and retrieve embeddings using FAISS.
- Integrate Groq LLM for generating healthcare responses.
- Build and test a PDF-based Healthcare Assistant Chatbot.

### Technologies Used
- Python
- Google Colab
- Groq API
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow
- Sentence Transformers
- FAISS
- NumPy
- HTML

### Implementation

1. **Library Installation:** Installed the required libraries for PDF processing, OCR, embeddings, vector search, and Groq integration.
2. **PDF Upload:** Uploaded a healthcare knowledge PDF using Google Colab.
3. **Text Extraction:** Extracted text from PDF documents using PyMuPDF and used Tesseract OCR for scanned pages.
4. **Text Chunking:** Divided the extracted healthcare information into smaller chunks with overlapping text.
5. **Embedding Generation:** Used the Sentence Transformer model `all-MiniLM-L6-v2` to generate embeddings for the text chunks.
6. **FAISS Vector Database:** Created a FAISS index to store embeddings and perform similarity searches.
7. **Groq Integration:** Configured the Groq API using the `openai/gpt-oss-120b` model.
8. **Information Retrieval:** Retrieved the three most relevant text chunks based on the user's question.
9. **Healthcare Chatbot:** Generated context-based healthcare responses using the retrieved information and Groq LLM.
10. **Testing:** Tested the chatbot with multiple healthcare-related questions and displayed retrieved source information.
11. **Index Saving:** Saved and loaded the FAISS vector index for reuse.
12. **RAG Visualization:** Created an HTML visualization to represent the Retrieval-Augmented Generation workflow.

### Project Structure

```text
Day-05/
│
├── README.md
├── Day5_Task.ipynb
├── sample_healthcare_knowledge.pdf
└── Healthcare_RAG_Visualization.html
```

### How to Run

1. Open `Day5_Task.ipynb` in Google Colab.
2. Run the library installation and import cells.
3. Upload `sample_healthcare_knowledge.pdf` when prompted.
4. Add your Groq API key in Colab Secrets with the name `GROQ_API_KEY`.
5. Execute all notebook cells sequentially.
6. Test the Healthcare Assistant Chatbot using healthcare-related questions.
7. Verify the retrieved information and generated responses.
8. Open `Healthcare_RAG_Visualization.html` in a browser to view the RAG workflow.

### Workshop
One Person Company – AI Agents Workshop  
Department of Technical Training (DoTT)  
Aditya University – 2026
