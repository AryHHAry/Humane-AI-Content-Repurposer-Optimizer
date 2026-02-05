# 🔧 Technical Documentation

Dokumentasi teknis untuk developer yang ingin memahami atau extend Humane AI Content Repurposer.

---

## 📐 Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                   User Interface                     │
│              (Streamlit Frontend)                    │
└─────────────┬───────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────┐
│              Main Application (app.py)               │
│  ┌──────────────────────────────────────────────┐   │
│  │  Input Processing & Configuration             │   │
│  └──────────────┬───────────────────────────────┘   │
│                 ▼                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │  Core Processing Engine                       │   │
│  │  • Bias Detection                             │   │
│  │  • Inclusivity Analysis                       │   │
│  │  • Personalization Matching                   │   │
│  │  • Quantum Entanglement Simulation           │   │
│  └──────────────┬───────────────────────────────┘   │
│                 ▼                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │  Content Generation & Repurposing             │   │
│  └──────────────┬───────────────────────────────┘   │
│                 ▼                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │  Analytics & Visualization                    │   │
│  │  • Metrics Calculation                        │   │
│  │  • Charts & Graphs                            │   │
│  │  • Recommendations Engine                     │   │
│  └──────────────┬───────────────────────────────┘   │
│                 ▼                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │  Export & Download                            │   │
│  │  • PDF Generation                             │   │
│  │  • CSV/Excel Export                           │   │
│  │  • JSON Bundle                                │   │
│  └──────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

---

## 🧩 Core Components

### 1. Bias Detection Module

**Function:** `calculate_bias_probability(content, ethics_level)`

**Algorithm:**
```python
# Keyword-based detection
bias_keywords = ['gender', 'race', 'stereotype', 'discriminate', 'bias', 'prejudice']
bias_count = sum(1 for word in bias_keywords if word in content.lower())

# Calculate base bias
base_bias = min(0.3, bias_count * 0.05)

# Ethics level adjustment
ethics_multiplier = 0.7 if ethics_level == "Advanced" else 1.0

# Add realistic variance
bias_prob = base_bias * ethics_multiplier + np.random.normal(0, 0.05)
```

**Input:**
- `content` (str): Text to analyze
- `ethics_level` (str): "Basic" or "Advanced (Quantum Fairness)"

**Output:**
- `bias_prob` (float): Probability 0-1, where higher = more bias

**Future Enhancement:**
- Integrate Hugging Face transformers model
- Use `facebook/bart-large-mnli` for zero-shot classification
- Fine-tune on Indonesian bias dataset

---

### 2. Inclusivity Analysis Module

**Function:** `calculate_inclusivity(content, tone, custom_guidelines)`

**Algorithm:**
```python
# Keyword matching
inclusive_keywords = ['diverse', 'inclusive', 'equitable', 'accessible', 
                      'fair', 'equal', 'community', 'sustainable', 
                      'empathy', 'respect']

inclusive_count = sum(1 for word in inclusive_keywords if word in content.lower())

# Tone bonus
tone_bonus = 0.1 if tone == "Empathetic" else 0.05

# Custom guidelines bonus
guidelines_bonus = 0.05 if custom_guidelines else 0

# Calculate score
inclusivity = min(1.0, (inclusive_count * 0.1) + tone_bonus + guidelines_bonus + 0.5)
```

**Input:**
- `content` (str): Text to analyze
- `tone` (str): Selected tone
- `custom_guidelines` (str): Optional custom rules

**Output:**
- `inclusivity` (float): Score 0-1, where higher = more inclusive

**Future Enhancement:**
- NLP sentiment analysis dengan VADER
- Cultural context awareness (Indonesian values)
- Industry-specific inclusivity metrics

---

### 3. Personalization Matching Module

**Function:** `calculate_personalization_fit(content, audience_profile)`

**Algorithm:**
```python
# TF-IDF Vectorization
vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
texts = [content, audience_profile]
tfidf_matrix = vectorizer.fit_transform(texts)

# Cosine Similarity
similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

# Quantum-inspired boost
quantum_boost = np.random.uniform(0.05, 0.15)

personalization_fit = min(1.0, similarity + quantum_boost)
```

**Dependencies:**
- `sklearn.feature_extraction.text.TfidfVectorizer`
- `sklearn.metrics.pairwise.cosine_similarity`

**Input:**
- `content` (str): Repurposed content
- `audience_profile` (str): User-defined audience description

**Output:**
- `personalization_fit` (float): Score 0-1, where >0.7 = high match

**Future Enhancement:**
- Use sentence-transformers for semantic similarity
- Multi-dimensional audience vectors
- Learning from user feedback

---

### 4. Quantum-Inspired Entanglement Module

**Function:** `quantum_inspired_entanglement(audience_profile, tone, platform)`

**Algorithm:**
```python
# Define value nodes
values = ['sustainability', 'social_impact', 'inclusivity', 'innovation', 'ethics']

# Create correlation matrix
entanglement_matrix = np.zeros((len(values), len(values)))

for i in range(len(values)):
    for j in range(len(values)):
        if i != j:
            # Simulate quantum correlation
            correlation = np.random.uniform(0.3, 0.9)
            
            # Boost for semantically related concepts
            if related_concepts(values[i], values[j]):
                correlation *= 1.3
            
            entanglement_matrix[i][j] = min(1.0, correlation)

# Identify strong links (>0.5)
strong_links = [(values[i], values[j], entanglement_matrix[i][j]) 
                for i, j in combinations if entanglement_matrix[i][j] > 0.5]
```

**Note:** Not actual quantum computing. Simulates entanglement concept for value correlation modeling.

**Output:**
- `entanglement_matrix` (np.array): NxN correlation matrix
- `values` (list): Value node labels
- `strong_links` (list): Tuples of (value1, value2, correlation)

**Future Enhancement:**
- Actual Pennylane quantum circuit simulation
- Variational quantum algorithm for optimization
- Real-time entanglement updates based on user behavior

---

### 5. Fair Score Calculation

**Function:** `calculate_fair_score(bias_prob, inclusivity, personalization_fit)`

**Formula:**
```
Fair Score = ((1 - Bias Prob) × 50% + Inclusivity × 30% + Personalization Fit × 20%) × 100%
```

**Weights Rationale:**
- **50% Bias:** Most critical for ethical content
- **30% Inclusivity:** Important for humane approach
- **20% Personalization:** Ensures audience fit

**Confidence Interval:**
```python
uncertainty = np.random.uniform(8, 12)  # ±10% base
confidence_interval = (fair_score - uncertainty, fair_score + uncertainty)
```

**Output:**
- `fair_score` (float): 0-100%
- `uncertainty` (float): ±% range

---

## 📊 Data Models

### Configuration Object
```python
config = {
    'user_name': str,          # Creator/user name
    'date': datetime,          # Processing date
    'tone': str,               # "Empathetic" | "Inspirational" | "Professional" | "Casual"
    'platform': str,           # "LinkedIn" | "Twitter/X" | "TikTok" | "Instagram" | "YouTube"
    'ethics_level': str,       # "Basic" | "Advanced (Quantum Fairness)"
    'length': str,             # "Short" | "Medium" | "Long"
    'audience_profile': str,   # Free text description
    'custom_guidelines': str   # Optional custom rules
}
```

### Ethics Report Object
```python
ethics_report = {
    'fair_score': float,                    # 0-100
    'uncertainty': float,                   # ±% range
    'bias_probability': float,              # 0-100
    'inclusivity_score': float,             # 0-100
    'personalization_score': float,         # 0-100
    'confidence_interval': tuple,           # (min, max)
    'benchmark_comparison': {
        'average_ai_content_2026': float,   # 75.0
        'difference': float                 # Your score - average
    },
    'quantum_fairness_flag': bool          # True if high scores
}
```

### Content Variant Object
```python
variant = {
    'type': str,          # "Post LinkedIn #1"
    'content': str,       # Generated text
    'length': int,        # Word count
    'platform': str       # Target platform
}
```

---

## 🔌 API Design (Future)

### Endpoint Structure

#### 1. Repurpose Content
```
POST /api/v1/repurpose
Content-Type: application/json
Authorization: Bearer <api_key>

{
  "content": "...",
  "config": { /* configuration object */ }
}

Response: {
  "status": "success",
  "request_id": "req_123",
  "results": { /* ethics report + variants */ },
  "credits_used": 1
}
```

#### 2. Batch Processing
```
POST /api/v1/repurpose/batch
Content-Type: application/json
Authorization: Bearer <api_key>

{
  "batch_name": "Campaign Q1",
  "contents": [
    { "id": "1", "content": "...", "config": {} }
  ]
}

Response: {
  "status": "processing",
  "batch_id": "batch_123",
  "estimated_completion": "ISO8601 timestamp"
}
```

#### 3. Analytics
```
GET /api/v1/analytics/user/{user_id}
Authorization: Bearer <api_key>

Response: {
  "statistics": {
    "total_repurposes": int,
    "average_fair_score": float,
    /* more metrics */
  }
}
```

---

## 🧪 Testing Strategy

### Unit Tests
```python
import pytest

def test_bias_detection():
    biased_content = "Women are not good at programming"
    bias = calculate_bias_probability(biased_content, "Basic")
    assert bias > 0.3, "Should detect high bias"

def test_inclusivity():
    inclusive_content = "Our diverse team creates accessible solutions for all"
    score = calculate_inclusivity(inclusive_content, "Empathetic", "")
    assert score > 0.7, "Should score high on inclusivity"

def test_fair_score_calculation():
    score, uncertainty = calculate_fair_score(0.1, 0.8, 0.75)
    assert 70 <= score <= 95, "Fair score should be in expected range"
```

### Integration Tests
```python
def test_full_workflow():
    content = "Sample long-form content..."
    config = {
        'tone': 'Empathetic',
        'platform': 'LinkedIn',
        'ethics_level': 'Advanced',
        'audience_profile': 'Tech professionals'
    }
    
    # Process
    results = process_content(content, config)
    
    # Validate
    assert 'fair_score' in results
    assert len(results['variants']) == 5
    assert results['fair_score'] >= 0
```

### Performance Tests
```python
import time

def test_processing_speed():
    content = "..." * 1000  # Long content
    start = time.time()
    results = process_content(content, default_config)
    duration = time.time() - start
    
    assert duration < 5.0, "Should process in under 5 seconds"
```

---

## ⚡ Performance Optimization

### 1. Caching
```python
# Streamlit native caching
@st.cache_data
def calculate_bias_probability(content, ethics_level):
    # Expensive computation
    pass

# Cache TTL for frequently changing data
@st.cache_data(ttl=3600)  # 1 hour
def fetch_benchmarks():
    pass
```

### 2. Lazy Loading
```python
# Load visualization only when tab is active
if selected_tab == "Visualization":
    fig = create_visualization(ethics_report)
    st.pyplot(fig)
```

### 3. Batch Processing
```python
# Process multiple contents efficiently
def batch_process(contents):
    # Vectorize operations
    vectorizer = TfidfVectorizer()
    all_texts = [c['content'] for c in contents]
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    
    # Parallel processing
    with concurrent.futures.ThreadPoolExecutor() as executor:
        results = executor.map(process_single, contents)
```

### 4. Database Optimization
```python
# Future: Use indexes
CREATE INDEX idx_user_id ON repurposes(user_id);
CREATE INDEX idx_created_at ON repurposes(created_at);

# Use connection pooling
from sqlalchemy import create_engine
engine = create_engine('postgresql://...', pool_size=20)
```

---

## 🔒 Security Considerations

### 1. Input Validation
```python
def validate_content(content):
    if not content or len(content.strip()) < 100:
        raise ValueError("Content too short")
    if len(content) > 50000:
        raise ValueError("Content too long")
    
    # Sanitize HTML/scripts
    clean_content = bleach.clean(content)
    return clean_content
```

### 2. Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler

limiter = Limiter(key_func=get_remote_address)

@limiter.limit("5/minute")
def repurpose_endpoint():
    # Protected endpoint
    pass
```

### 3. API Key Management
```python
# Hash API keys before storage
import hashlib

def hash_api_key(key):
    return hashlib.sha256(key.encode()).hexdigest()

# Validate on each request
def validate_api_key(provided_key):
    hashed = hash_api_key(provided_key)
    return db.query(APIKey).filter_by(key_hash=hashed).first()
```

---

## 📦 Deployment Checklist

- [ ] Update dependencies in requirements.txt
- [ ] Set environment variables (if any)
- [ ] Configure Streamlit secrets (for API keys)
- [ ] Test all functionality locally
- [ ] Run performance benchmarks
- [ ] Set up error logging (Sentry)
- [ ] Configure SSL certificate
- [ ] Set up CDN for static assets
- [ ] Implement analytics tracking
- [ ] Set up automated backups
- [ ] Configure monitoring (uptime, performance)
- [ ] Document all configuration
- [ ] Create rollback plan

---

## 🐛 Common Issues & Solutions

### Issue 1: Slow Processing
**Solution:**
- Enable caching: `@st.cache_data`
- Reduce TF-IDF max_features
- Use lighter visualization libraries

### Issue 2: Memory Leak
**Solution:**
- Clear large objects after use: `del large_object`
- Use generators for large datasets
- Implement session state cleanup

### Issue 3: Inconsistent Scores
**Solution:**
- Seed random number generator: `np.random.seed(42)`
- Use deterministic algorithms
- Add explanation for variance

### Issue 4: PDF Generation Fails
**Solution:**
- Check fpdf encoding (use 'latin-1')
- Limit content length
- Use alternative libraries (reportlab)

---

## 📚 Code Style Guide

### Python (PEP 8)
```python
# Good
def calculate_fair_score(bias_prob, inclusivity, personalization_fit):
    """
    Calculate overall fair score.
    
    Args:
        bias_prob (float): Bias probability 0-1
        inclusivity (float): Inclusivity score 0-1
        personalization_fit (float): Personalization score 0-1
    
    Returns:
        tuple: (fair_score, uncertainty)
    """
    fair_score = ((1 - bias_prob) * 0.5 + 
                  inclusivity * 0.3 + 
                  personalization_fit * 0.2) * 100
    
    uncertainty = np.random.uniform(8, 12)
    
    return fair_score, uncertainty
```

### Naming Conventions
- Functions: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_CASE`
- Private: `_leading_underscore`

---

## 🔄 Version Control

### Git Workflow
```bash
# Feature branch
git checkout -b feature/bias-detection-v2

# Commit messages
git commit -m "feat: improve bias detection with ML model"
git commit -m "fix: resolve PDF export encoding issue"
git commit -m "docs: update API documentation"

# Semantic versioning
v1.0.0  # Major.Minor.Patch
```

### Changelog
```markdown
## [1.0.0] - 2026-02-05
### Added
- Initial release
- Bias detection module
- Inclusivity analysis
- Quantum-inspired personalization

### Changed
- Improved TF-IDF performance

### Fixed
- PDF export encoding issue
```

---

**Last Updated:** February 5, 2026  
**Maintainer:** Ary HH (aryhharyanto@proton.me)  
**Project:** Humane AI Content Repurposer Optimizer
