# Sentiment Analyzer with Mistral

A full-stack sentiment analysis application that uses Mistral AI to analyze the emotional tone of text input. The project features a clean Streamlit frontend and a FastAPI backend, providing real-time sentiment classification.

## 🚀 Features

- **Real-time Sentiment Analysis**: Analyze text sentiment using Mistral AI model
- **Modern Web Interface**: Clean and intuitive Streamlit-based UI
- **Keyboard Shortcuts**: Press `Ctrl+Enter` to analyze text without clicking
- **RESTful API**: FastAPI backend for scalable sentiment analysis
- **Error Handling**: Comprehensive error handling and user feedback
- **Responsive Design**: Works seamlessly across different screen sizes

## 🏗️ Architecture

```
project-2/
├── backend/
│   └── main.py          # FastAPI server with sentiment analysis endpoint
├── frontend/
│   └── app.py           # Streamlit web application
└── README.md            # Project documentation
```

## 🔧 Technologies Used

- **Backend**: FastAPI, Python
- **Frontend**: Streamlit, HTML/CSS/JavaScript
- **AI Model**: Mistral (via Ollama)
- **HTTP Client**: Requests library

## 📋 Prerequisites

Before running this project, make sure you have:

1. **Python 3.8+** installed on your system
2. **Ollama** installed and running locally
3. **Mistral model** downloaded in Ollama:
   ```bash
   ollama pull mistral:latest
   ```

## 🚦 Installation & Setup

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd project-2

# Or download and extract the project files
```

### 2. Install Required Dependencies
```bash
# Install FastAPI and dependencies for backend
pip install fastapi uvicorn requests

# Install Streamlit for frontend
pip install streamlit requests
```

### 3. Start Ollama Service
Make sure Ollama is running with the Mistral model:
```bash
# Start Ollama (if not already running)
ollama serve

# Verify Mistral model is available
ollama list
```

## 🏃‍♂️ Running the Application

### Step 1: Start the Backend Server
Open a terminal and navigate to the backend directory:
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at: `http://localhost:8000`
- API documentation: `http://localhost:8000/docs`

### Step 2: Start the Frontend Application
Open another terminal and navigate to the frontend directory:
```bash
cd frontend
streamlit run app.py
```

The web application will open automatically at: `http://localhost:8501`

## 💡 Usage

1. **Access the Web Interface**: Open your browser to `http://localhost:8501`
2. **Enter Text**: Type or paste the text you want to analyze in the text area
3. **Analyze Sentiment**: 
   - Click the "Analyze" button, OR
   - Press `Ctrl+Enter` for quick submission
4. **View Results**: The sentiment classification (Positive, Negative, or Neutral) will appear below

### Example Inputs:
- *"I love this new feature!"* → **Positive**
- *"This is terrible and disappointing"* → **Negative**
- *"The weather is okay today"* → **Neutral**

## 🔌 API Endpoints

### POST `/analyze/`
Analyzes the sentiment of provided text.

**Request:**
```bash
curl -X POST "http://localhost:8000/analyze/" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "text=Your text here"
```

**Response:**
```json
{
  "sentiment": "Positive"
}
```

## ⚠️ Troubleshooting

### Common Issues:

**1. "Could not connect to the backend server"**
- Ensure the FastAPI backend is running on port 8000
- Check if Ollama service is running
- Verify the Mistral model is downloaded

**2. "Connection refused" when calling Ollama**
- Start Ollama service: `ollama serve`
- Ensure Ollama is running on default port 11434

**3. Ctrl+Enter not working**
- Make sure you're clicking inside the text area first
- Try refreshing the Streamlit page

### Checking Services:
```bash
# Check if backend is running
curl http://localhost:8000/docs

# Check if Ollama is running
curl http://localhost:11434/api/tags
```

## 🛠️ Development

### Project Structure Details:
- `backend/main.py`: FastAPI application with sentiment analysis endpoint
- `frontend/app.py`: Streamlit web interface with custom JavaScript for keyboard shortcuts

### Adding Features:
- **New Models**: Modify the model name in `backend/main.py`
- **UI Improvements**: Customize the Streamlit interface in `frontend/app.py`
- **Additional Endpoints**: Extend the FastAPI backend with more analysis features

## 📝 Notes

- The application requires an active internet connection for the first-time model download
- Sentiment analysis accuracy depends on the Mistral model's training data
- The app processes text locally through Ollama for privacy

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!