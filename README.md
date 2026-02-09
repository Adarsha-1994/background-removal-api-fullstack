# 🎨 Background Removal API

AI-powered API to remove backgrounds from images. Built with FastAPI and Rembg.

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the API
python main.py
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Interactive docs available at: `http://localhost:8000/docs`

## 🔑 Authentication

All requests require an API key in the header:

```
X-API-Key: your_api_key_here
```

## 💰 Pricing Tiers

| Tier | Requests/Month | Price |
|------|----------------|-------|
| Free | 50 | $0 |
| Starter | 1,000 | $19/month |
| Pro | 10,000 | $49/month |
| Enterprise | 100,000 | $199/month |

## 🔧 Endpoints

### 1. Create API Key

**POST** `/create-key`

```bash
curl -X POST "http://localhost:8000/create-key?tier=free"
```

Response:
```json
{
  "api_key": "bgr_xxxxxxxxxxx",
  "tier": "free",
  "limit": 50,
  "price": 0,
  "message": "Store this key securely. You won't be able to see it again."
}
```

### 2. Remove Background

**POST** `/remove-bg`

```bash
curl -X POST "http://localhost:8000/remove-bg" \
  -H "X-API-Key: bgr_your_api_key_here" \
  -F "file=@image.jpg" \
  -F "output_format=png" \
  --output result.png
```

**Parameters:**
- `file` (required): Image file (JPEG, PNG, WebP)
- `output_format` (optional): Output format (`png` or `webp`, default: `png`)

**Headers:**
- `X-API-Key`: Your API key

**Response:**
- Image file with transparent background
- Headers include usage information:
  - `X-Usage-Remaining`: Remaining requests
  - `X-Usage-Limit`: Total monthly limit

### 3. Check Usage

**GET** `/usage`

```bash
curl -X GET "http://localhost:8000/usage" \
  -H "X-API-Key: bgr_your_api_key_here"
```

Response:
```json
{
  "api_key": "bgr_xxxxx...",
  "tier": "free",
  "usage_this_month": 5,
  "limit": 50,
  "remaining": 45,
  "percentage_used": 10.0
}
```

### 4. Get Pricing

**GET** `/pricing`

```bash
curl -X GET "http://localhost:8000/pricing"
```

### 5. Health Check

**GET** `/health`

```bash
curl -X GET "http://localhost:8000/health"
```

## 💻 Code Examples

### Python

```python
import requests

# Your API key
API_KEY = "bgr_your_api_key_here"
API_URL = "http://localhost:8000/remove-bg"

# Remove background
with open("image.jpg", "rb") as f:
    response = requests.post(
        API_URL,
        headers={"X-API-Key": API_KEY},
        files={"file": f},
        data={"output_format": "png"}
    )

# Save result
with open("output.png", "wb") as f:
    f.write(response.content)

print(f"Remaining requests: {response.headers.get('X-Usage-Remaining')}")
```

### JavaScript (Node.js)

```javascript
const FormData = require('form-data');
const fs = require('fs');
const axios = require('axios');

async function removeBackground(imagePath) {
  const form = new FormData();
  form.append('file', fs.createReadStream(imagePath));
  form.append('output_format', 'png');

  const response = await axios.post('http://localhost:8000/remove-bg', form, {
    headers: {
      'X-API-Key': 'bgr_your_api_key_here',
      ...form.getHeaders()
    },
    responseType: 'arraybuffer'
  });

  fs.writeFileSync('output.png', response.data);
  console.log(`Remaining: ${response.headers['x-usage-remaining']}`);
}

removeBackground('image.jpg');
```

### cURL

```bash
# Create API key
curl -X POST "http://localhost:8000/create-key?tier=free"

# Remove background
curl -X POST "http://localhost:8000/remove-bg" \
  -H "X-API-Key: bgr_your_api_key_here" \
  -F "file=@image.jpg" \
  -F "output_format=png" \
  --output result.png

# Check usage
curl -X GET "http://localhost:8000/usage" \
  -H "X-API-Key: bgr_your_api_key_here"
```

## 🗄️ Database Schema

The API uses SQLite with two tables:

### api_keys
```sql
id INTEGER PRIMARY KEY
key TEXT UNIQUE
tier TEXT (free/starter/pro/enterprise)
created_at TIMESTAMP
is_active BOOLEAN
```

### usage
```sql
id INTEGER PRIMARY KEY
api_key TEXT
timestamp TIMESTAMP
success BOOLEAN
image_size INTEGER
```

## 📊 Rate Limiting

- Rate limits are based on monthly quotas
- Resets on the 1st of each month
- Usage tracked per API key
- Exceeding limit returns HTTP 429

## 🚀 Deployment

### Railway / Render / Heroku

1. Create new project
2. Connect GitHub repo
3. Set environment variables
4. Deploy!

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "main.py"]
```

Build and run:
```bash
docker build -t bg-removal-api .
docker run -p 8000:8000 bg-removal-api
```

## 🔒 Security Notes

1. **Never expose API keys** in client-side code
2. Use HTTPS in production
3. Store keys in environment variables
4. Rotate keys regularly
5. Monitor usage for anomalies

## 📈 Monitoring

Track these metrics:
- Total API calls per day/month
- Success/error rates
- Average processing time
- Most active API keys
- Popular output formats

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **AI Model**: Rembg (U²-Net)
- **Database**: SQLite (upgrade to PostgreSQL for production)
- **Image Processing**: Pillow
- **Async**: Uvicorn

## 📝 Roadmap

- [ ] Add Stripe payment integration
- [ ] Implement webhook notifications
- [ ] Add batch processing endpoint
- [ ] Support custom model training
- [ ] Add image optimization options
- [ ] Implement caching layer
- [ ] Add analytics dashboard
- [ ] Support video background removal

## 🤝 Support

- Docs: `/docs`
- Email: support@yourapi.com
- Issues: GitHub Issues

## 📄 License

MIT License - feel free to use commercially!

---

Built with ❤️ using FastAPI and Rembg
