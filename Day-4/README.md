# Day 04 - One Person Company: AI Agents Workshop

## Project: Healthcare Assistant Chatbot

### Overview
This project focuses on building an AI-powered Healthcare Assistant Chatbot using LangChain and Groq. The chatbot provides general healthcare information, handles user queries through AI tools, and stores selected queries in Google Sheets.

### Objective
- Integrate Groq LLM with LangChain.
- Understand Google authentication and Google Sheets integration.
- Use Pydantic for structured data validation.
- Create custom healthcare tools using LangChain.
- Build an AI agent using multiple tools.
- Maintain conversation history.
- Store healthcare queries in Google Sheets.

### Technologies Used
- Python
- Google Colab
- Groq API
- LangChain
- LangChain-Groq
- Pydantic
- Google Sheets
- gspread

### Implementation

1. **Groq Integration:** Configured the Groq LLM using the ChatGroq class.
2. **Google Authentication:** Connected Google Colab with Google Sheets.
3. **Pydantic Model:** Created a HealthQuery model to validate healthcare query details.
4. **Healthcare Information:** Prepared general health information about diet, hydration, sleep, exercise, and hygiene.
5. **Custom Tools:** Developed tools to retrieve health information, provide emergency guidance, and log healthcare queries.
6. **AI Agent:** Created a Healthcare Assistant Agent using LangChain's create_agent.
7. **Conversation History:** Maintained previous messages to support conversational interactions.
8. **Google Sheets Logging:** Stored user queries with their name, category, and status.

### Project Structure

```text
Day-04/
│
├── README.md
└── Day4_Task.ipynb
```

### How to Run

1. Open `Day4_Task.ipynb` in Google Colab.
2. Add your Groq API key in Colab Secrets with the name `GROQ_API_KEY`.
3. Run the installation and configuration cells.
4. Authenticate your Google account.
5. Create and connect the Google Sheet.
6. Execute the remaining cells sequentially.
7. Test the Healthcare Assistant Chatbot.
8. Verify saved queries in Google Sheets.

### Workshop
One Person Company – AI Agents Workshop  
Department of Technical Training (DoTT)  
Aditya University – 2026
