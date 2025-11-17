import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from gensim.models import Word2Vec
from gensim.models.phrases import Phrases, Phraser
import networkx as nx
from collections import Counter
import re
from datetime import datetime, timedelta

class RecommendationEngine:
    def __init__(self):
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.word2vec_model = None
        self.tfidf_matrix = None
        self.paper_ids = None
        
    def preprocess_text(self, text):
        """Preprocess text for NLP analysis"""
        if pd.isna(text):
            return ""
        # Convert to lowercase and remove special characters
        text = re.sub(r'[^a-zA-Z\s]', '', str(text).lower())
        return text
    
    def build_tfidf_model(self, papers_df):
        """Build TF-IDF model for content-based filtering"""
        # Combine title, abstract, and keywords for better representation
        paper_texts = (
            papers_df['title'].fillna('') + ' ' +
            papers_df['abstract'].fillna('') + ' ' +
            papers_df['keywords'].fillna('')
        ).apply(self.preprocess_text)
        
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(paper_texts)
        self.paper_ids = papers_df['id'].values
        return self.tfidf_matrix
    
    def build_word2vec_model(self, papers_df):
        """Build Word2Vec model for semantic similarity"""
        # Tokenize papers for Word2Vec
        tokenized_papers = []
        for _, paper in papers_df.iterrows():
            text = self.preprocess_text(
                paper['title'] + ' ' + paper['abstract'] + ' ' + paper['keywords']
            )
            tokens = text.split()
            tokenized_papers.append(tokens)
        
        # Train Word2Vec model
        self.word2vec_model = Word2Vec(
            tokenized_papers,
            vector_size=100,
            window=5,
            min_count=2,
            workers=4,
            epochs=10
        )
        
        return self.word2vec_model
    
    def get_content_based_recommendations(self, paper_id, papers_df, n_recommendations=10):
        """Get recommendations based on paper content similarity"""
        if self.tfidf_matrix is None:
            self.build_tfidf_model(papers_df)
        
        # Find paper index
        paper_idx = papers_df[papers_df['id'] == paper_id].index[0]
        
        # Calculate cosine similarities
        similarities = cosine_similarity(
            self.tfidf_matrix[paper_idx],
            self.tfidf_matrix
        ).flatten()
        
        # Get top similar papers (excluding the input paper itself)
        similar_indices = similarities.argsort()[::-1][1:n_recommendations+1]
        
        recommendations = []
        for idx in similar_indices:
            paper = papers_df.iloc[idx]
            recommendations.append({
                'id': paper['id'],
                'title': paper['title'],
                'authors': paper['authors'],
                'abstract': paper['abstract'],
                'year': paper['year'],
                'citations': paper['citations'],
                'similarity_score': float(similarities[idx])
            })
        
        return recommendations
    
    def get_interest_based_recommendations(self, user_interests, papers_df, n_recommendations=15):
        """Get recommendations based on user interests"""
        if self.tfidf_matrix is None:
            self.build_tfidf_model(papers_df)
        
        # Vectorize user interests
        interests_text = ' '.join(user_interests.split(','))
        interests_vector = self.tfidf_vectorizer.transform([interests_text])
        
        # Calculate similarity between interests and papers
        similarities = cosine_similarity(interests_vector, self.tfidf_matrix).flatten()
        
        # Get top matching papers
        top_indices = similarities.argsort()[::-1][:n_recommendations]
        
        recommendations = []
        for idx in top_indices:
            paper = papers_df.iloc[idx]
            recommendations.append({
                'id': paper['id'],
                'title': paper['title'],
                'authors': paper['authors'],
                'abstract': paper['abstract'],
                'year': paper['year'],
                'citations': paper['citations'],
                'relevance_score': float(similarities[idx])
            })
        
        return recommendations
    
    def build_citation_network(self, papers_df):
        """Build citation network for analysis"""
        G = nx.DiGraph()
        
        # Add papers as nodes
        for _, paper in papers_df.iterrows():
            G.add_node(paper['id'], 
                      title=paper['title'],
                      year=paper['year'],
                      citations=paper['citations'])
        
        # Simulate citation relationships (in real scenario, you'd have actual citation data)
        # This is a simplified version for demonstration
        for i, paper1 in papers_df.iterrows():
            # Papers tend to cite older papers in the same field
            potential_citations = papers_df[
                (papers_df['year'] < paper1['year']) & 
                (papers_df['keywords'].str.contains(paper1['keywords'].split(',')[0] if pd.notna(paper1['keywords']) else '', na=False))
            ]
            
            if not potential_citations.empty:
                # Cite 2-5 random older papers
                n_citations = min(np.random.randint(2, 6), len(potential_citations))
                cited_papers = potential_citations.sample(n_citations)
                
                for _, cited_paper in cited_papers.iterrows():
                    G.add_edge(paper1['id'], cited_paper['id'])
        
        # Convert to JSON-serializable format
        nodes = [{'id': node, **data} for node, data in G.nodes(data=True)]
        edges = [{'source': u, 'target': v} for u, v in G.edges()]
        
        return {
            'nodes': nodes,
            'edges': edges,
            'metrics': {
                'num_papers': G.number_of_nodes(),
                'num_citations': G.number_of_edges(),
                'density': nx.density(G)
            }
        }
    
    def analyze_research_trends(self, papers_df):
        """Analyze research trends over time"""
        # Convert numpy int64 to regular Python int for JSON serialization
        trends_data = {}
    
        for year in sorted(papers_df['year'].unique()):
            year_papers = papers_df[papers_df['year'] == year]
            all_keywords = []
        
            for keywords in year_papers['keywords'].dropna():
                keyword_list = [k.strip().lower() for k in keywords.split(',')]
                all_keywords.extend(keyword_list)
        
            # Get top keywords for the year
            keyword_counts = Counter(all_keywords)
            # Convert year to regular Python int for JSON serialization
            trends_data[int(year)] = dict(keyword_counts.most_common(10))
    
        return trends_data