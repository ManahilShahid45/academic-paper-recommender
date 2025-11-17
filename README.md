# 📚 Academic Paper Recommendation System

A sophisticated web application that provides personalized academic paper recommendations using advanced NLP techniques and machine learning algorithms.

## 🎯 Project Overview

This project addresses the challenge of discovering relevant research papers in the ever-expanding academic landscape. By combining content-based filtering, citation network analysis, and research trend prediction, it helps researchers and students find papers tailored to their specific interests and research domains.

## ✨ Key Features

### 🔍 Intelligent Search
- **Multi-field Search**: Search across paper titles, abstracts, and keywords
- **Real-time Results**: Instant filtering and relevance ranking
- **Advanced Filtering**: Context-aware search results

### 🎯 Smart Recommendations
- **Content-Based Filtering**: Uses TF-IDF and cosine similarity
- **Personalized Suggestions**: Recommendations based on user interests
- **Similar Paper Discovery**: Find papers related to ones you already like

### 📊 Research Analytics
- **Trend Analysis**: Visualize research trends over time
- **Citation Networks**: Explore paper relationships and influence
- **Domain Insights**: Understand research landscape across fields

### 🤖 AI-Powered Features
- **Automatic Summarization**: AI-generated paper summaries
- **Key Phrase Extraction**: Identify important concepts automatically
- **Semantic Analysis**: Understand paper content and context

### 💡 User Experience
- **Modern UI**: Clean, responsive design with Bootstrap
- **Interactive Visualizations**: Plotly charts and graphs
- **Paper Management**: Save and organize favorite papers
- **Export Capabilities**: Download citations and references

## 🛠️ Technology Stack

### Backend
- **Flask** - Python web framework
- **Pandas & NumPy** - Data manipulation and analysis
- **Scikit-learn** - Machine learning and TF-IDF implementation
- **Gensim** - Word2Vec and semantic analysis
- **spaCy** - Advanced NLP processing
- **NLTK** - Text processing and tokenization

### Frontend
- **HTML5/CSS3** - Structure and styling
- **JavaScript** - Interactive functionality
- **Bootstrap 5** - Responsive UI framework
- **Plotly** - Data visualization
- **Font Awesome** - Icons

### Data & ML
- **TF-IDF Vectorization** - Content-based filtering
- **Cosine Similarity** - Recommendation scoring
- **Word2Vec** - Semantic paper similarity
- **NetworkX** - Citation network analysis
- **Automatic Summarization** - Abstract condensation

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation & Running

1. **Clone and setup:**
```bash
# Create and activate virtual environment (recommended)
python -m venv paper_env
source paper_env/bin/activate  # On Windows: paper_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

2. **Generate sample data:**
```bash
python data/sample_data.py
```

3. **Run the application:**
```bash
python app.py
```

4. **Access the application:**
```bash
Open your browser and navigate to http://localhost:5000
```

# 💡 How to Use

## Basic Usage
- **Browse Papers:** View trending papers on the homepage.  
- **Search:** Use the search bar to find specific papers.  
- **Get Recommendations:** Enter your research interests for personalized suggestions.  
- **Explore Details:** Click on any paper to view detailed information.  

## Advanced Features
- **Save Papers:** Click the bookmark icon to save papers to your local library.  
- **Research Trends:** View evolving research topics in the trends chart.  
- **Citation Network:** Explore how papers reference each other.  
- **AI Summaries:** Get condensed versions of paper abstracts.  

# 🎨 Features in Detail

## Recommendation Engine
- **Content-Based Filtering:** Analyzes paper content using TF-IDF vectors.  
- **Semantic Similarity:** Uses Word2Vec for deeper understanding.  
- **Hybrid Approach:** Combines multiple recommendation strategies.  

## NLP Processing
- **Text Preprocessing:** Cleans and normalizes academic text.  
- **Key Phrase Extraction:** Identifies important concepts automatically.  
- **Automatic Summarization:** Generates concise paper summaries.  

## Data Visualization
- **Interactive Charts:** Research trends visualized with Plotly.  
- **Network Graphs:** Citation relationships visualization.  
- **Responsive Design:** Works on desktop and mobile devices.  

# 🔧 Customization

## Adding Real Data
Replace the sample data with real academic papers by modifying `data/sample_data.py` or connecting to APIs like:  
- **arXiv API**  
- **Semantic Scholar API**  
- **CrossRef API**  

## Extending Features
- Add user authentication.  
- Implement collaborative filtering.  
- Integrate with reference managers.  
- Add PDF upload and parsing.  

# 📊 Sample Data
The application includes 200 sample academic papers across domains:  
- Machine Learning & AI  
- Computer Vision  
- Natural Language Processing  
- Data Science  
- Cybersecurity  

Each paper includes realistic titles, abstracts, author lists, citation counts, and publication years.
