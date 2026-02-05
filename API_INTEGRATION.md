# 🔌 API Integration Guide

Dokumentasi untuk future API integrations dengan Humane AI Content Repurposer.

## 📋 Overview

Tool ini didesain dengan extensibility untuk API integrations. File ini mendokumentasikan struktur data dan endpoint yang akan diimplementasikan untuk v2.0+.

## 🚀 Planned API Endpoints (v2.0)

### 1. Content Repurpose API

**Endpoint:** `POST /api/v1/repurpose`

**Request Body:**
```json
{
  "user_id": "user_123",
  "content": "Your long-form content here...",
  "config": {
    "tone": "empathetic",
    "platform": "linkedin",
    "ethics_level": "advanced",
    "length": "medium",
    "audience_profile": "Tech enthusiast with social awareness",
    "custom_guidelines": "Avoid AI overload critique"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "request_id": "req_abc123",
  "results": {
    "fair_score": 87.5,
    "uncertainty": 10.2,
    "bias_probability": 12.3,
    "inclusivity_score": 85.7,
    "personalization_score": 78.9,
    "variants": [
      {
        "type": "Post LinkedIn #1",
        "content": "Generated content...",
        "length": 150,
        "platform": "linkedin"
      }
    ],
    "recommendations": [
      "Tambahkan inclusive values untuk meningkatkan inklusivitas 15%"
    ],
    "quantum_entanglement": {
      "strong_links": [
        ["sustainability", "social_impact", 0.85]
      ]
    }
  },
  "credits_used": 1,
  "credits_remaining": 99
}
```

**Rate Limits:**
- Free tier: 5 requests/month
- Pro tier: 100 requests/month
- Agency tier: 1000 requests/month
- Enterprise: Unlimited

---

### 2. Batch Repurpose API

**Endpoint:** `POST /api/v1/repurpose/batch`

**Request Body:**
```json
{
  "user_id": "user_123",
  "batch_name": "Q1 Content Campaign",
  "contents": [
    {
      "id": "content_1",
      "content": "First article...",
      "config": { /* same as single repurpose */ }
    },
    {
      "id": "content_2",
      "content": "Second article...",
      "config": { /* same as single repurpose */ }
    }
  ]
}
```

**Response:**
```json
{
  "status": "processing",
  "batch_id": "batch_xyz789",
  "estimated_completion": "2026-02-05T10:30:00Z",
  "webhook_url": "https://your-app.com/webhook"
}
```

**Webhook Payload (on completion):**
```json
{
  "batch_id": "batch_xyz789",
  "status": "completed",
  "results": [
    {
      "content_id": "content_1",
      "results": { /* same as single repurpose */ }
    }
  ],
  "summary": {
    "total": 2,
    "successful": 2,
    "failed": 0,
    "average_fair_score": 86.5
  }
}
```

---

### 3. Analytics API

**Endpoint:** `GET /api/v1/analytics/user/{user_id}`

**Response:**
```json
{
  "user_id": "user_123",
  "period": "last_30_days",
  "statistics": {
    "total_repurposes": 45,
    "average_fair_score": 85.2,
    "average_bias": 13.5,
    "average_inclusivity": 82.1,
    "average_personalization": 76.8,
    "platforms_used": {
      "linkedin": 20,
      "twitter": 15,
      "tiktok": 10
    },
    "improvement_trend": "+12.5%"
  },
  "recommendations": [
    "Your fair scores improved by 12.5% this month!",
    "Consider using Advanced Ethics Level more often"
  ]
}
```

---

### 4. Model Fine-Tuning API (Enterprise)

**Endpoint:** `POST /api/v1/models/finetune`

**Request Body:**
```json
{
  "user_id": "enterprise_user_123",
  "model_name": "custom_bias_detector_v1",
  "training_data": [
    {
      "content": "Sample content...",
      "labels": {
        "bias_score": 0.15,
        "inclusive": true
      }
    }
  ],
  "config": {
    "base_model": "huggingface/bias-detector-base",
    "epochs": 10,
    "learning_rate": 0.0001
  }
}
```

**Response:**
```json
{
  "status": "training",
  "job_id": "train_abc123",
  "estimated_completion": "2026-02-05T15:00:00Z",
  "model_endpoint": "https://api.humaneai.com/models/custom_bias_detector_v1"
}
```

---

## 🔗 Integration Examples

### Python SDK

```python
import requests

class HumaneAIClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.humaneai.com/v1"
        
    def repurpose_content(self, content, config):
        response = requests.post(
            f"{self.base_url}/repurpose",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={
                "content": content,
                "config": config
            }
        )
        return response.json()

# Usage
client = HumaneAIClient("your_api_key")
result = client.repurpose_content(
    content="Your article...",
    config={
        "tone": "empathetic",
        "platform": "linkedin",
        "ethics_level": "advanced"
    }
)
print(f"Fair Score: {result['results']['fair_score']}")
```

### JavaScript/Node.js

```javascript
const axios = require('axios');

class HumaneAIClient {
  constructor(apiKey) {
    this.apiKey = apiKey;
    this.baseURL = 'https://api.humaneai.com/v1';
  }
  
  async repurposeContent(content, config) {
    const response = await axios.post(
      `${this.baseURL}/repurpose`,
      { content, config },
      { headers: { Authorization: `Bearer ${this.apiKey}` } }
    );
    return response.data;
  }
}

// Usage
const client = new HumaneAIClient('your_api_key');
const result = await client.repurposeContent(
  'Your article...',
  {
    tone: 'empathetic',
    platform: 'linkedin',
    ethics_level: 'advanced'
  }
);
console.log(`Fair Score: ${result.results.fair_score}`);
```

---

## 🎨 Third-Party Integrations

### 1. Canva Integration

**Purpose:** Auto-generate social media designs

```python
# Webhook from Humane AI to Canva
POST https://api.canva.com/v1/designs/create
Headers:
  Authorization: Bearer CANVA_API_KEY
Body:
{
  "design_type": "instagram_post",
  "title": "Humane AI Generated Post",
  "content": {
    "text": "Generated content from Humane AI...",
    "template_id": "template_123"
  }
}
```

### 2. Buffer/Hootsuite Integration

**Purpose:** Auto-schedule posts

```python
# Post to Buffer API
POST https://api.bufferapp.com/1/updates/create.json
Params:
  access_token: BUFFER_TOKEN
  text: "Generated content..."
  profile_ids[]: LINKEDIN_PROFILE_ID
  scheduled_at: 2026-02-06T10:00:00Z
```

### 3. Google Drive Integration

**Purpose:** Save repurposed content to Drive

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Upload to Google Drive
service = build('drive', 'v3', credentials=creds)
file_metadata = {'name': 'repurposed_content.pdf'}
media = MediaFileUpload('content.pdf')
file = service.files().create(
    body=file_metadata,
    media_body=media
).execute()
```

### 4. Zapier/Make Integration

**Webhook Trigger:**
```json
{
  "trigger": "content_repurposed",
  "data": {
    "fair_score": 87.5,
    "variants": [...],
    "user_email": "user@example.com"
  }
}
```

**Actions:**
- Send email notification (Gmail)
- Create task (Asana/Trello)
- Update spreadsheet (Google Sheets)
- Post to Slack channel

---

## 🔐 Authentication

### API Key Authentication (Current Plan)

```bash
# Request header
Authorization: Bearer sk_live_abc123xyz789
```

### OAuth 2.0 (Future)

```
# Authorization URL
GET https://api.humaneai.com/oauth/authorize
  ?client_id=YOUR_CLIENT_ID
  &redirect_uri=YOUR_REDIRECT_URI
  &response_type=code
  &scope=repurpose:read repurpose:write analytics:read

# Token exchange
POST https://api.humaneai.com/oauth/token
  grant_type=authorization_code
  &code=AUTH_CODE
  &client_id=YOUR_CLIENT_ID
  &client_secret=YOUR_CLIENT_SECRET
```

---

## 📊 Webhook Events

Subscribe to events for real-time notifications:

### Available Events:
- `content.repurposed` - Content successfully repurposed
- `batch.completed` - Batch processing completed
- `model.trained` - Custom model training completed
- `credits.low` - Credits below threshold
- `analytics.weekly` - Weekly analytics summary

### Webhook Setup:
```bash
POST /api/v1/webhooks
{
  "url": "https://your-app.com/webhook",
  "events": ["content.repurposed", "credits.low"],
  "secret": "your_webhook_secret"
}
```

### Webhook Verification:
```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    expected = hmac.new(
        secret.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature)
```

---

## 🚀 Usage Tracking

All API calls are tracked for:
- **Credits:** Deducted per request
- **Analytics:** Usage patterns, success rates
- **Optimization:** Model performance improvements

### Example Analytics Query:
```python
GET /api/v1/analytics/usage
{
  "period": "2026-01",
  "total_requests": 150,
  "successful": 147,
  "failed": 3,
  "average_response_time": "2.5s",
  "credits_used": 150,
  "top_platforms": ["linkedin", "twitter"]
}
```

---

## 💡 Best Practices

1. **Rate Limiting:**
   - Implement exponential backoff for retries
   - Cache results when possible
   - Use batch API for multiple contents

2. **Error Handling:**
   ```python
   try:
       result = client.repurpose_content(content, config)
   except RateLimitError:
       time.sleep(60)  # Wait and retry
   except APIError as e:
       log_error(e)
       notify_team()
   ```

3. **Webhooks:**
   - Always verify webhook signatures
   - Implement idempotency
   - Queue processing for reliability

4. **Security:**
   - Store API keys in environment variables
   - Rotate keys regularly
   - Use HTTPS only
   - Implement IP whitelisting for webhooks

---

## 📞 Support

**API Support:** api-support@humaneai.com  
**Documentation:** https://docs.humaneai.com  
**Status Page:** https://status.humaneai.com

**Created by:** Ary HH (aryhharyanto@proton.me)  
**Project:** Humane AI Content Repurposer Optimizer
