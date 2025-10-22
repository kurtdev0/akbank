# 🎬 Movie RAG Chatbot

A full-stack Retrieval Augmented Generation (RAG) chatbot that helps users discover and learn about movies through natural language conversations.

## 🌟 Features

- **Intelligent Movie Chat**: Ask questions about movie plots, actors, directors, and more
- **RAG Pipeline**: Advanced retrieval-augmented generation for accurate, context-aware responses
- **Movie Recommendations**: Get personalized movie suggestions based on genre, director, and rating preferences
- **Interactive UI**: Beautiful Streamlit interface with example questions and easy navigation
- **Vector Search**: Fast similarity search using ChromaDB for relevant movie information

## 🏗️ Architecture

### Tech Stack
- **LLM**: OpenAI GPT-4o
- **Embeddings**: text-embedding-3-small
- **Vector Database**: ChromaDB
- **RAG Framework**: LangChain
- **Web UI**: Streamlit
- **Data Processing**: Pandas, NumPy

### Project Structure
```
movie-rag-chatbot/
├── app/                    # Core RAG pipeline
│   ├── __init__.py
│   ├── config.py          # Configuration settings
│   ├── data_loader.py     # Data loading and preprocessing
│   ├── vector_store.py    # ChromaDB vector store management
│   ├── rag_pipeline.py    # RAG pipeline implementation
│   └── main.py           # Main application class
├── data/                  # Movie dataset
│   └── movies_dataset.json
├── ui/                    # Streamlit interface
│   └── streamlit_app.py
├── requirements.txt       # Python dependencies
├── run_app.py           # Application launcher
├── env_template.txt     # Environment variables template
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd movie-rag-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the template
   cp env_template.txt .env
   
   # Edit .env and add your OpenAI API key
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the application**
   ```bash
   python run_app.py
   ```

   Or directly with Streamlit:
   ```bash
   streamlit run ui/streamlit_app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 📊 Dataset

The application uses a curated movie dataset containing:
- **15 popular movies** with comprehensive information
- **Movie metadata**: Title, year, genre, director, cast, rating
- **Detailed plots**: Rich descriptions for better context retrieval
- **IMDB integration**: Links to original movie data

### Sample Movies Included:
- The Shawshank Redemption (1994)
- The Godfather (1972)
- The Dark Knight (2008)
- Pulp Fiction (1994)
- Inception (2010)
- And 10 more popular films...

## 🔧 How It Works

### RAG Pipeline Flow

1. **Data Ingestion**: Movie data is loaded and preprocessed
2. **Document Creation**: Each movie is converted into structured documents
3. **Text Chunking**: Documents are split into manageable chunks
4. **Embedding Generation**: Text chunks are converted to vector embeddings
5. **Vector Storage**: Embeddings are stored in ChromaDB
6. **Query Processing**: User queries are embedded and matched against stored vectors
7. **Context Retrieval**: Most relevant movie information is retrieved
8. **Response Generation**: GPT-4o generates responses using retrieved context

### Key Components

#### 1. Data Loader (`app/data_loader.py`)
- Loads movie data from JSON files
- Creates structured documents with metadata
- Handles text chunking for optimal retrieval

#### 2. Vector Store (`app/vector_store.py`)
- Manages ChromaDB operations
- Handles embedding generation and storage
- Provides similarity search functionality

#### 3. RAG Pipeline (`app/rag_pipeline.py`)
- Orchestrates the retrieval and generation process
- Implements prompt engineering for movie-specific responses
- Handles recommendation logic

#### 4. Streamlit UI (`ui/streamlit_app.py`)
- Interactive chat interface
- Example questions for easy testing
- Movie recommendation system
- Responsive design with custom styling

## 💬 Usage Examples

### Chat Questions
- "What is the plot of The Shawshank Redemption?"
- "Who directed The Dark Knight?"
- "What are some good drama movies?"
- "Tell me about Christopher Nolan's movies"
- "What is the rating of Pulp Fiction?"

### Movie Recommendations
Use the "Film Önerisi Al" (Get Movie Recommendations) feature:
- Select your favorite genre
- Choose a preferred director (optional)
- Set minimum rating threshold
- Get personalized movie suggestions

## 🎯 Features in Detail

### Intelligent Chat
- **Context-Aware Responses**: Uses retrieved movie information for accurate answers
- **Natural Language Processing**: Understands various question formats
- **Conversational Interface**: Maintains chat history and context

### Movie Recommendations
- **Genre-Based Filtering**: Filter by Action, Drama, Sci-Fi, etc.
- **Director Preferences**: Get movies from specific directors
- **Rating Thresholds**: Set minimum rating requirements
- **Personalized Results**: AI-powered suggestions based on preferences

### User Experience
- **Example Questions**: Pre-built questions for easy testing
- **Responsive Design**: Works on desktop and mobile
- **Real-time Processing**: Fast response times with loading indicators
- **Error Handling**: Graceful error messages and recovery

## 🔧 Configuration

### Environment Variables
```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
OPENAI_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
```

### Customization Options
- **Chunk Size**: Adjust document chunking in `app/config.py`
- **Top-K Results**: Modify number of retrieved documents
- **Model Settings**: Change temperature and other LLM parameters
- **UI Styling**: Customize colors and layout in Streamlit app

## 🚀 Deployment

### Local Development
```bash
python run_app.py
```

### Production Deployment
1. **Docker** (recommended):
   ```dockerfile
   FROM python:3.9-slim
   COPY . /app
   WORKDIR /app
   RUN pip install -r requirements.txt
   EXPOSE 8501
   CMD ["streamlit", "run", "ui/streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

2. **Streamlit Cloud**: Deploy directly from GitHub
3. **AWS/GCP/Azure**: Use container services

## 📈 Performance

- **Vector Search**: Sub-second similarity search
- **Response Time**: 2-5 seconds for complex queries
- **Memory Usage**: ~500MB for 15 movies dataset
- **Scalability**: Easily expandable to thousands of movies

## 🔮 Future Enhancements

- [ ] **Expanded Dataset**: Add more movies from TMDB/IMDB APIs
- [ ] **User Profiles**: Save user preferences and chat history
- [ ] **Advanced Filters**: Filter by release year, country, language
- [ ] **Movie Comparisons**: Compare multiple movies side-by-side
- [ ] **Sentiment Analysis**: Analyze movie reviews and ratings
- [ ] **Multi-language Support**: Support for multiple languages
- [ ] **Voice Interface**: Add speech-to-text capabilities

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for providing the GPT-4o model and embeddings
- **LangChain** for the excellent RAG framework
- **ChromaDB** for efficient vector storage
- **Streamlit** for the beautiful web interface
- **Movie Database** contributors for the sample dataset

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Create a new issue with detailed description
3. Contact the maintainers

## 🌐 Demo

**Live Demo**: [Coming Soon - Deploy to Streamlit Cloud]

**Local Demo**: Run `python run_app.py` and visit `http://localhost:8501`

---

**Made with ❤️ for movie lovers and AI enthusiasts**

*This project demonstrates the power of RAG (Retrieval Augmented Generation) in creating intelligent, context-aware chatbots for specific domains.*
