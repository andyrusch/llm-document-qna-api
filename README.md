# LLM Document Q&A API

A production-ready FastAPI application that enables users to upload documents (PDFs) and ask questions about their content using OpenAI's GPT models and LangChain. This project demonstrates modern LLM integration, document processing, vector embeddings, and retrieval-augmented generation (RAG) patterns.

## 🚀 Features

- **Document Upload & Processing**: Upload PDF documents and automatically extract text content
- **Intelligent Text Chunking**: Smart document segmentation with configurable chunk sizes and overlap
- **Vector Embeddings**: Uses OpenAI's `text-embedding-3-large` model for semantic document representation
- **FAISS Vector Store**: Efficient similarity search using Facebook's FAISS library
- **Retrieval-Augmented Generation (RAG)**: Combines document retrieval with GPT-4 for accurate, context-aware answers
- **FastAPI Framework**: Modern, async Python web framework with automatic OpenAPI documentation
- **Docker Support**: Containerized deployment with Docker Compose for easy setup
- **Production Ready**: Includes proper error handling, type hints, and scalable architecture

## 🏗️ Architecture

The application follows a clean, modular architecture:

```
app/
├── main.py                 # FastAPI application entry point
├── routes/
│   └── qna.py             # Q&A endpoint definitions
├── services/
│   └── document_processor.py  # Core document processing logic
└── utils/
    └── embeddings.py      # Embedding model configuration
```

### Key Components

1. **Document Processor** (`services/document_processor.py`):
   - Handles PDF parsing using PyPDF
   - Implements recursive text splitting for optimal chunk sizes
   - Creates FAISS vector stores for efficient similarity search
   - Manages the RAG pipeline with LangChain

2. **Q&A Routes** (`routes/qna.py`):
   - Provides RESTful API endpoints
   - Handles file uploads and form data
   - Integrates with document processing services

3. **Embeddings Utility** (`utils/embeddings.py`):
   - Configures OpenAI embedding models
   - Centralizes embedding configuration for consistency

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python 3.11+)
- **LLM**: OpenAI GPT-4 Turbo
- **Embeddings**: OpenAI text-embedding-3-large
- **Vector Store**: FAISS (Facebook AI Similarity Search)
- **Document Processing**: LangChain + PyPDF
- **Containerization**: Docker & Docker Compose
- **ASGI Server**: Uvicorn

## 📋 Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose
- OpenAI API key

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd llm-document-qna-api
```

### 2. Environment Setup

Copy the example environment file and update it with your values:

```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your actual values
# Update OPENAI_API_KEY with your actual OpenAI API key
```

### 3. Run with Docker Compose (Recommended)

```bash
# Build and start the application
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

The API will be available at `http://localhost:8080`

### 4. Alternative: Local Development

If you prefer to run locally without Docker:

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

## 📚 API Documentation

Once the application is running, you can access:

- **Interactive API Docs**: `http://localhost:8080/docs` (Swagger UI)
- **ReDoc Documentation**: `http://localhost:8080/redoc`
- **OpenAPI Schema**: `http://localhost:8080/openapi.json`

### API Endpoints

#### POST `/qna/ask`

Upload a document and ask a question about its content.

**Parameters:**
- `file` (UploadFile): PDF document to process
- `question` (string): Question to ask about the document

**Example Request:**
```bash
curl -X POST "http://localhost:8080/qna/ask" \
  -F "file=@document.pdf" \
  -F "question=What is the main topic of this document?"
```

**Example Response:**
```json
{
  "answer": "The main topic of this document is..."
}
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes | - |

### Document Processing Settings

The following settings can be modified in `app/services/document_processor.py`:

- **Chunk Size**: Currently set to 1000 characters
- **Chunk Overlap**: Currently set to 200 characters
- **LLM Model**: Currently using `gpt-4-turbo-preview`
- **Embedding Model**: Currently using `text-embedding-3-large`

## 🐳 Docker Configuration

### Dockerfile Features

- Based on Python 3.11 slim image for optimal size
- Includes system dependencies for PDF processing
- Optimized layer caching for faster builds
- Proper Python path configuration

### Docker Compose Features

- Volume mounting for development (hot reload)
- Environment file integration
- Port mapping (8080:8080)
- Automatic restart policies

## 🧪 Testing the API

### Using curl

```bash
# Test the health endpoint
curl http://localhost:8080/docs

# Upload a document and ask a question
curl -X POST "http://localhost:8080/qna/ask" \
  -F "file=@sample.pdf" \
  -F "question=What are the key findings in this document?"
```

### Using Python requests

```python
import requests

# Upload document and ask question
with open('document.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:8080/qna/ask',
        files={'file': f},
        data={'question': 'What is this document about?'}
    )
    
result = response.json()
print(result['answer'])
```

## 🔍 How It Works

1. **Document Upload**: User uploads a PDF file via the `/qna/ask` endpoint
2. **Text Extraction**: PyPDF extracts text content from the PDF
3. **Text Chunking**: Document is split into overlapping chunks for optimal processing
4. **Embedding Generation**: Each chunk is converted to vector embeddings using OpenAI
5. **Vector Storage**: Embeddings are stored in a FAISS vector database
6. **Question Processing**: User's question is converted to embeddings
7. **Similarity Search**: FAISS finds the most relevant document chunks
8. **Answer Generation**: GPT-4 generates an answer using retrieved context
9. **Response**: Structured JSON response with the generated answer

## 🚀 Production Considerations

### Performance Optimization

- **Async Processing**: FastAPI's async capabilities for handling concurrent requests
- **Vector Store Caching**: Consider implementing vector store persistence
- **Rate Limiting**: Add rate limiting for API endpoints
- **Load Balancing**: Use multiple container instances behind a load balancer

### Security

- **API Key Management**: Store OpenAI API keys securely
- **Input Validation**: Validate file types and sizes
- **CORS Configuration**: Configure CORS for production domains
- **Authentication**: Consider adding API authentication

### Monitoring

- **Logging**: Implement structured logging
- **Metrics**: Add application metrics and monitoring
- **Health Checks**: Implement health check endpoints
- **Error Tracking**: Integrate error tracking services

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) for the excellent web framework
- [LangChain](https://langchain.com/) for LLM integration tools
- [OpenAI](https://openai.com/) for powerful language models
- [FAISS](https://github.com/facebookresearch/faiss) for efficient similarity search

## 📞 Support

For questions, issues, or contributions, please open an issue on the GitHub repository.