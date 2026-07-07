# AI Research Assistant

An intelligent research assistant powered by LangGraph and LangChain that can search the web and provide answers to user queries.

## Features

- **Web Search Integration**: Uses Tavily Search API to find relevant information
- **LLM-powered Responses**: Powered by Groq's Mixtral model for fast inference
- **REST API**: FastAPI-based REST API for easy integration
- **Async Support**: Built with async/await for high performance

## Project Structure

```
AI-Research-Assistant/
├── app/
│   ├── main.py                 # FastAPI application
│   ├── agents/
│   │   └── research_agent.py   # LangGraph agent definition
│   ├── schemas/
│   │   └── state.py            # State schema definitions
│   └── tools/
│       └── search.py           # Search tool utilities
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not in repo)
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd AI-Research-Assistant
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your API keys:
```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Running the Application

Start the development server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

### API Documentation

Visit the interactive API docs at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### POST `/ask`

Ask the AI research assistant a question.

**Request:**
```json
{
  "query": "What is machine learning?"
}
```

**Response:**
```json
{
  "response": "Machine learning is a subset of artificial intelligence..."
}
```

## Environment Variables

- `GROQ_API_KEY`: Your Groq API key (get it from [console.groq.com](https://console.groq.com))
- `TAVILY_API_KEY`: Your Tavily Search API key (get it from [tavily.com](https://tavily.com))

## Technologies Used

- **FastAPI**: Modern web framework for building APIs
- **LangChain**: LLM framework for building AI applications
- **LangGraph**: Graph-based agent orchestration
- **Groq**: Fast LLM inference
- **Tavily**: Web search API
- **Pydantic**: Data validation using Python type hints

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
