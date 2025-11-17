import spacy
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import re

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class NLPProcessor:
    def __init__(self):
        # Load spaCy model (use smaller model if performance is concern)
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("spaCy English model not found. Please install with: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        self.stop_words = set(stopwords.words('english'))
    
    def preprocess_text(self, text):
        """Clean and preprocess text for NLP tasks"""
        if pd.isna(text):
            return ""
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', str(text))
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def extract_key_phrases(self, text, max_phrases=10):
        """Extract key phrases from text using noun chunks"""
        if self.nlp is None or not text:
            return []
    
        doc = self.nlp(text)
        key_phrases = []
    
        # Extract noun chunks as key phrases (corrected method)
        for chunk in doc.noun_chunks:
            phrase = chunk.text.strip()
            if len(phrase.split()) >= 1 and len(phrase) > 3:  # Adjusted filter
                key_phrases.append(phrase)
    
        # Remove duplicates while preserving order
        seen = set()
        unique_phrases = []
        for phrase in key_phrases:
            if phrase not in seen and len(phrase) > 3:
                seen.add(phrase)
                unique_phrases.append(phrase)
    
        return unique_phrases[:max_phrases]
    
    def generate_summary(self, text, max_sentences=3):
        """Generate extractive summary using TF-IDF scoring"""
        if not text or len(text.split()) < 50:
            return text  # Return original if text is too short
        
        # Tokenize into sentences
        sentences = sent_tokenize(text)
        
        if len(sentences) <= max_sentences:
            return text
        
        # Preprocess sentences
        preprocessed_sentences = [self.preprocess_text(sent) for sent in sentences]
        
        # Calculate TF-IDF scores
        vectorizer = TfidfVectorizer(stop_words='english')
        try:
            tfidf_matrix = vectorizer.fit_transform(preprocessed_sentences)
        except:
            return " ".join(sentences[:max_sentences])
        
        # Calculate sentence scores (sum of TF-IDF scores for words in sentence)
        sentence_scores = tfidf_matrix.sum(axis=1).flatten().tolist()[0]
        
        # Get top sentences
        ranked_sentences = sorted(
            [(score, idx) for idx, score in enumerate(sentence_scores)],
            reverse=True
        )
        
        # Get top N sentences in original order
        top_indices = sorted([idx for _, idx in ranked_sentences[:max_sentences]])
        summary = ' '.join([sentences[i] for i in top_indices])
        
        return summary
    
    def analyze_sentiment(self, text):
        """Simple sentiment analysis for paper abstracts"""
        if not text:
            return 'neutral'
        
        positive_words = {
            'improve', 'better', 'success', 'effective', 'efficient', 
            'accurate', 'novel', 'innovative', 'significant', 'breakthrough',
            'advance', 'superior', 'excellent', 'outstanding'
        }
        
        negative_words = {
            'limitation', 'challenge', 'difficult', 'problem', 'issue',
            'fail', 'poor', 'inadequate', 'weak', 'drawback'
        }
        
        words = set(self.preprocess_text(text).split())
        
        positive_count = len(words.intersection(positive_words))
        negative_count = len(words.intersection(negative_words))
        
        if positive_count > negative_count:
            return 'positive'
        elif negative_count > positive_count:
            return 'negative'
        else:
            return 'neutral'