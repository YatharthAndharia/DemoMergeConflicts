# FastAPI + Streamlit Project

A simple project structure with FastAPI backend and Streamlit frontend for health monitoring.

## 📁 Project Structure

```
.
├── app/                    # FastAPI application
│   ├── __init__.py
│   └── main.py            # FastAPI server with health check endpoint
├── streamlitapp/          # Streamlit application
│   ├── __init__.py
│   └── health_test.py     # Streamlit health check dashboard
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── .env.example          # Environment variables example
├── run.sh                # Script to run both servers
└── README.md             # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository** (if applicable)
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional)
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## 🏃 Running the Applications

### Quick Start (Both Servers)

```bash
chmod +x run.sh
./run.sh
```

### Start FastAPI Server

**Option 1: Using Python directly**
```bash
cd app
python main.py
```

**Option 2: Using Uvicorn**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The FastAPI server will be available at:
- **API**: http://localhost:8000
- **Interactive Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

### Start Streamlit App

In a new terminal:
```bash
streamlit run streamlitapp/health_test.py
```

The Streamlit app will be available at:
- **Dashboard**: http://localhost:8501

## 📡 API Endpoints

### FastAPI Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint - Welcome message |
| `/health` | GET | Health check endpoint - Returns service status |

### Example Response

**GET /health**
```json
{
  "status": "healthy",
  "service": "FastAPI Server",
  "message": "Service is running successfully"
}
```

## 🎨 Streamlit Dashboard Features

- **Health Check**: Check if the FastAPI server is running
- **Server Information**: Get basic server information
- **Real-time Status**: Monitor response times and status codes
- **Interactive UI**: Easy-to-use interface with visual feedback

## 🛠️ Development

### Running in Development Mode

**FastAPI with auto-reload:**
```bash
uvicorn app.main:app --reload
```

**Streamlit with auto-reload:**
```bash
streamlit run streamlitapp/health_test.py
```

### Project Configuration

Edit the `.env` file to customize:
- FastAPI host and port
- Streamlit server settings

## 📦 Dependencies

### FastAPI Dependencies
- `fastapi` - Modern web framework for building APIs
- `uvicorn` - ASGI server for FastAPI
- `pydantic` - Data validation

### Streamlit Dependencies
- `streamlit` - Web app framework
- `requests` - HTTP library for API calls

## 🧪 Testing the Health Check

### Using cURL
```bash
curl http://localhost:8000/health
```

### Using Python
```python
import requests
response = requests.get('http://localhost:8000/health')
print(response.json())
```

### Using the Streamlit Dashboard
1. Start both servers (FastAPI and Streamlit)
2. Open http://localhost:8501 in your browser
3. Click the "Check Health Status" button

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or feedback, please open an issue in the repository.
