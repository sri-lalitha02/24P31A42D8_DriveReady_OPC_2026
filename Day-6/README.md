# Day 06 - One Person Company: AI Agents Workshop

## Project: Healthcare Assistant Chatbot

### Overview

This project focuses on building an AI-powered Healthcare Assistant Chatbot using LangChain, LangGraph, and Groq. The chatbot classifies user messages based on intent, provides general healthcare information, handles healthcare query registration, and routes requests through a structured AI workflow.

### Objective

- Integrate Groq LLM with LangChain.
- Understand intent classification using Pydantic.
- Create custom healthcare tools using LangChain.
- Build FAQ and Request Agents using LangChain.
- Implement conditional routing using LangGraph.
- Understand state management in LangGraph.
- Develop a structured healthcare chatbot workflow.
- Test healthcare FAQs, query registration, and user greetings.

### Technologies Used

- Python
- Google Colab
- Groq API
- LangChain
- LangChain-Groq
- LangGraph
- Pydantic
- Typing Extensions

### Implementation

1. **Groq Integration:** Configured the Groq LLM using the ChatGroq class with the `openai/gpt-oss-120b` model.
2. **Pydantic Model:** Created an Intent model to classify user messages into Request, FAQ, and Other categories.
3. **Healthcare Information:** Prepared general health information about sleep, hydration, exercise, nutrition, balanced diet, and hygiene.
4. **Custom Tools:** Developed tools to search healthcare information and register healthcare queries.
5. **FAQ Agent:** Created an agent to answer general healthcare questions using the healthcare information search tool.
6. **Request Agent:** Created an agent to collect and register healthcare queries using the query logging tool.
7. **State Management:** Defined a HealthcareState using TypedDict to maintain message, intent, and reply information.
8. **LangGraph Workflow:** Built a StateGraph with classification, FAQ, Request, and Other nodes.
9. **Conditional Routing:** Implemented conditional edges to direct user messages to the appropriate agent based on the classified intent.
10. **Graph Visualization:** Visualized the LangGraph workflow using Mermaid.
11. **Testing:** Tested healthcare FAQs, query registration, and greeting messages.

### Project Structure

```text
Day-06/
│
├── README.md
└── Day6_Task.ipynb
```

### How to Run

1. Open `Day6_Task.ipynb` in Google Colab.
2. Add your Groq API key in Colab Secrets with the name `GROQ_API_KEY`.
3. Run the installation and configuration cells.
4. Execute the healthcare information and tool creation cells.
5. Create the FAQ and Request Agents.
6. Build and compile the LangGraph workflow.
7. Execute the graph visualization cell.
8. Run the test cases and verify the chatbot responses.
9. Check the registered healthcare queries in the query log.

### Healthcare Safety

- Provides general healthcare information only.
- Does not diagnose diseases or prescribe medicines.
- Advises users to consult qualified healthcare professionals for personal medical concerns.
- Recommends contacting local emergency services in emergencies.
- Avoids collecting unnecessary sensitive personal information.

**Note:** Healthcare query records are maintained in a temporary Python list and are not permanently stored in a database.

### Workshop

One Person Company – AI Agents Workshop  
Department of Technical Training (DoTT)  
Aditya University 
