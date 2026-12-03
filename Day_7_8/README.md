# Day 07–08 - One Person Company: AI Agents Workshop

## Project: Healthcare Support AI

### Overview

This project focuses on building a Multi-Agent Healthcare Support AI application using LangChain, LangGraph, and Groq.

The application uses multiple specialized AI agents coordinated by a Supervisor Agent to handle general healthcare questions, patient service requests, and safety-related messages through a structured workflow.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from healthcare reference documents and includes a Human-in-the-Loop approval mechanism before saving service requests.

### Objective

- Understand multi-agent AI architecture.
- Implement specialized AI agents for different healthcare tasks.
- Integrate Groq LLM using LangChain.
- Build agent workflows using LangGraph.
- Implement Supervisor Agent for task coordination.
- Use RAG to retrieve information from healthcare documents.
- Integrate ChromaDB for vector-based document retrieval.
- Implement healthcare service request handling.
- Add safety checks for potentially urgent messages.
- Implement human approval before saving service requests.
- Test the complete multi-agent workflow.

### Technologies Used

- Python
- Groq API
- LangChain
- LangChain-Groq
- LangGraph
- ChromaDB
- Pydantic
- Python-dotenv
- Virtual Environment (venv)

### Implementation

1. **Groq Integration:** Configured the Groq LLM using the ChatGroq class and API key stored in environment variables.

2. **Healthcare Knowledge Base:** Prepared healthcare reference information in `healthcare_docs/health_reference.txt` for answering general healthcare questions.

3. **RAG Implementation:** Used document retrieval to find relevant healthcare information and provide responses based on the available reference content.

4. **ChromaDB Integration:** Used ChromaDB as the vector database to store and retrieve healthcare document embeddings.

5. **State Management:** Created a shared state structure to maintain user messages, agent responses, and workflow information.

6. **Healthcare Q&A Agent:** Developed an agent to handle general healthcare questions using the healthcare knowledge base.

7. **Service Support Agent:** Developed an agent to understand appointment and follow-up requests and prepare structured service request information.

8. **Safety Agent:** Implemented safety checks to identify selected urgent health-related terms and provide appropriate safety guidance.

9. **Supervisor Agent:** Created a supervisor to understand incoming requests and coordinate the appropriate specialized agents.

10. **LangGraph Workflow:** Built a multi-agent workflow using LangGraph to manage agent execution and communication.

11. **Human-in-the-Loop:** Added a human approval step before saving healthcare service requests.

12. **Testing:** Tested general healthcare questions, daily healthy habit suggestions, and healthcare service-related interactions.

### Project Structure

```text
Day_7_8/
│
├── app.py
├── agents.py
├── graph.py
├── state.py
├── team.py
├── tools.py
├── requirements.txt
├── .gitignore
│
├── docs/
│   └── role_cards.md
│
└── healthcare_docs/
    └── health_reference.txt
```

### How to Run

1. Open the project folder in Visual Studio Code.
2. Create and activate a Python virtual environment.
3. Install the required dependencies using:

   `pip install -r requirements.txt`

4. Create a `.env` file in the project folder.
5. Add your Groq API key using the variable name `GROQ_API_KEY`.
6. Execute the application using:

   `python app.py`

7. Enter a healthcare-related question or service request.
8. Observe how the Supervisor Agent routes the request to the appropriate specialized agent.
9. Verify the generated response and source information.
10. Type `quit` to exit the application.

### Healthcare Safety

- Provides general healthcare information only.
- Does not diagnose diseases or prescribe medicines.
- Advises users to consult qualified healthcare professionals for personal medical concerns.
- Identifies selected potentially urgent health-related terms and provides safety guidance.
- Includes human approval before saving service requests.
- Does not replace professional medical care or emergency services.

### Future Enhancements

- Integrate Telegram for patient communication.
- Connect Google Sheets for healthcare service request management.
- Integrate Gmail for appointment and follow-up notifications.
- Improve safety detection and service request management.

### Workshop

One Person Company – AI Agents Workshop  
Department of Technical Training (DoTT)  
Aditya University
