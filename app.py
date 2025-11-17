from flask import Flask, render_template, request, jsonify, session
import pandas as pd
import json
from models.recommendation_engine import RecommendationEngine
from models.nlp_processor import NLPProcessor
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Initialize recommendation engine
recommender = RecommendationEngine()
nlp_processor = NLPProcessor()

# Load sample data
def load_sample_data():
    """Load or generate sample academic papers data"""
    data_path = 'data/papers.csv'
    if os.path.exists(data_path):
        return pd.read_csv(data_path)
    else:
        from data.sample_data import generate_sample_data
        return generate_sample_data()

@app.route('/')
def index():
    """Main page with search and paper browsing"""
    papers_df = load_sample_data()
    trending_papers = papers_df.nlargest(5, 'citations')
    
    # Get user interests from session or use default
    user_interests = session.get('user_interests', ['machine learning', 'artificial intelligence'])
    
    return render_template('index.html', 
                         trending_papers=trending_papers.to_dict('records'),
                         user_interests=user_interests)

@app.route('/search', methods=['POST'])
def search_papers():
    """Search papers by keywords, title, or abstract"""
    query = request.form.get('query', '')
    papers_df = load_sample_data()
    
    # Simple search implementation
    results = papers_df[
        papers_df['title'].str.contains(query, case=False, na=False) |
        papers_df['abstract'].str.contains(query, case=False, na=False) |
        papers_df['keywords'].str.contains(query, case=False, na=False)
    ]
    
    return render_template('index.html', 
                         search_results=results.to_dict('records'),
                         search_query=query)

@app.route('/recommend', methods=['POST'])
def get_recommendations():
    """Get personalized paper recommendations"""
    user_interests = request.form.get('interests', '')
    paper_id = request.form.get('paper_id')
    
    papers_df = load_sample_data()
    
    if paper_id:
        # Content-based recommendations based on a specific paper
        recommendations = recommender.get_content_based_recommendations(
            paper_id, papers_df, n_recommendations=10
        )
        method = "content_based"
        score_key = "similarity_score"
    else:
        # Recommendations based on user interests
        recommendations = recommender.get_interest_based_recommendations(
            user_interests, papers_df, n_recommendations=15
        )
        method = "interest_based"
        score_key = "relevance_score"
        session['user_interests'] = user_interests.split(',')
    
    # Generate summaries for recommended papers
    for paper in recommendations:
        paper['summary'] = nlp_processor.generate_summary(paper['abstract'])
        # Ensure score is available for templates
        paper['score'] = paper.get('similarity_score', paper.get('relevance_score', 0))
    
    return render_template('recommendations.html',
                         recommendations=recommendations,
                         method=method,
                         user_interests=user_interests,
                         score_key=score_key)
    
@app.route('/paper/<paper_id>')
def paper_detail(paper_id):
    """Show detailed paper information"""
    papers_df = load_sample_data()
    paper = papers_df[papers_df['id'] == paper_id].iloc[0]
    
    # Generate summary and key phrases
    paper_dict = paper.to_dict()
    paper_dict['summary'] = nlp_processor.generate_summary(paper['abstract'])
    paper_dict['key_phrases'] = nlp_processor.extract_key_phrases(paper['abstract'])
    
    # Get similar papers
    similar_papers = recommender.get_content_based_recommendations(
        paper_id, papers_df, n_recommendations=5
    )
    
    return render_template('paper_detail.html',
                         paper=paper_dict,
                         similar_papers=similar_papers)

@app.route('/api/trends')
def get_research_trends():
    """API endpoint for research trends visualization"""
    papers_df = load_sample_data()
    trends = recommender.analyze_research_trends(papers_df)
    return jsonify(trends)

@app.route('/api/citation_network')
def get_citation_network():
    """API endpoint for citation network data"""
    papers_df = load_sample_data()
    network_data = recommender.build_citation_network(papers_df)
    return jsonify(network_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)