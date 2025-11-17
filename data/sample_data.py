import pandas as pd
import numpy as np
from datetime import datetime
import uuid

def generate_sample_data(n_papers=200):
    """Generate realistic sample academic papers data"""
    np.random.seed(42)
    
    # Research domains and corresponding keywords
    research_domains = {
        'Machine Learning': [
            'deep learning, neural networks, computer vision',
            'natural language processing, transformers, BERT',
            'reinforcement learning, robotics, autonomous systems',
            'unsupervised learning, clustering, dimensionality reduction',
            'transfer learning, domain adaptation, few-shot learning'
        ],
        'Computer Vision': [
            'object detection, YOLO, convolutional networks',
            'image segmentation, U-Net, medical imaging',
            'face recognition, biometrics, security systems',
            'autonomous vehicles, scene understanding, lidar',
            'augmented reality, virtual reality, 3D reconstruction'
        ],
        'Natural Language Processing': [
            'sentiment analysis, opinion mining, social media',
            'machine translation, multilingual models, cross-lingual',
            'text generation, GPT, language models',
            'information extraction, named entity recognition',
            'question answering, chatbots, conversational AI'
        ],
        'Data Science': [
            'big data, distributed computing, spark',
            'data visualization, dashboards, business intelligence',
            'predictive analytics, time series, forecasting',
            'data mining, pattern recognition, association rules',
            'statistical learning, Bayesian methods, inference'
        ],
        'Cybersecurity': [
            'network security, intrusion detection, firewalls',
            'cryptography, blockchain, secure protocols',
            'malware analysis, virus detection, threat intelligence',
            'privacy preserving, anonymization, GDPR',
            'IoT security, embedded systems, hardware security'
        ]
    }
    
    authors_pool = [
        'Smith, J.', 'Johnson, A.', 'Williams, R.', 'Brown, M.', 'Jones, P.',
        'Garcia, L.', 'Miller, S.', 'Davis, T.', 'Rodriguez, C.', 'Martinez, K.',
        'Hernandez, D.', 'Lopez, J.', 'Gonzalez, M.', 'Wilson, B.', 'Anderson, T.',
        'Thomas, P.', 'Taylor, R.', 'Moore, S.', 'Jackson, M.', 'Martin, L.'
    ]
    
    papers = []
    
    for i in range(n_papers):
        paper_id = f"paper_{uuid.uuid4().hex[:8]}"
        
        # Select research domain
        domain = np.random.choice(list(research_domains.keys()))
        domain_keywords = np.random.choice(research_domains[domain])
        
        # Generate realistic paper title
        title_templates = [
            f"Advanced {domain} Approach for {np.random.choice(['Enhanced', 'Efficient', 'Scalable'])} Systems",
            f"Novel Framework for {domain} in {np.random.choice(['Real-world', 'Industrial', 'Academic'])} Applications",
            f"Deep Learning in {domain}: {np.random.choice(['Challenges', 'Opportunities', 'Future Directions'])}",
            f"{np.random.choice(['Survey', 'Comprehensive Study', 'Systematic Review'])} of {domain} Techniques",
            f"Hybrid Model for {domain} using {np.random.choice(['Neural Networks', 'Statistical Methods', 'Evolutionary Algorithms'])}"
        ]
        
        title = np.random.choice(title_templates)
        
        # Generate abstract
        abstract = f"This paper presents a {np.random.choice(['novel', 'innovative', 'efficient'])} approach to {domain.lower()}. "
        abstract += f"Our method demonstrates {np.random.choice(['significant improvements', 'substantial gains', 'remarkable performance'])} "
        abstract += f"in {np.random.choice(['accuracy', 'efficiency', 'scalability'])} compared to existing techniques. "
        abstract += f"The proposed framework addresses key challenges in {domain_keywords.split(',')[0]} "
        abstract += f"and offers practical applications for {np.random.choice(['industry', 'research', 'education'])}."
        
        # Select 2-4 random authors
        n_authors = np.random.randint(2, 5)
        authors = ', '.join(np.random.choice(authors_pool, n_authors, replace=False))
        
        # Generate year (2018-2023)
        year = np.random.randint(2018, 2024)
        
        # Generate citations (more recent papers have fewer citations)
        years_ago = 2024 - year
        base_citations = np.random.poisson(lam=10 * (years_ago ** 0.7))
        citations = max(0, base_citations + np.random.randint(-5, 15))
        
        papers.append({
            'id': paper_id,
            'title': title,
            'authors': authors,
            'abstract': abstract,
            'year': year,
            'citations': citations,
            'keywords': domain_keywords,
            'domain': domain
        })
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(papers)
    df.to_csv('data/papers.csv', index=False)
    print(f"Generated {len(papers)} sample papers in data/papers.csv")
    return df

if __name__ == "__main__":
    generate_sample_data()