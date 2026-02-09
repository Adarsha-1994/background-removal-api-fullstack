from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, Header
from fastapi.responses import StreamingResponse, JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from PIL import Image
from rembg import remove
import io
from datetime import datetime, timedelta
from typing import Optional
import secrets
import sqlite3
from contextlib import contextmanager
import os

# Import Stripe payment integration
try:
    from stripe_integration import router as stripe_router
    STRIPE_ENABLED = True
except ImportError:
    STRIPE_ENABLED = False
    print("Warning: Stripe integration not available. Install stripe package to enable payments.")

app = FastAPI(
    title="Background Removal API",
    description="Remove backgrounds from images with AI",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
DB_PATH = "api_usage.db"

@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Initialize database with tables"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        # API Keys table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS api_keys (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE NOT NULL,
                tier TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        """)
        
        # Usage table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usage (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                api_key TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN DEFAULT 1,
                image_size INTEGER,
                FOREIGN KEY (api_key) REFERENCES api_keys(key)
            )
        """)
        
        conn.commit()

# Initialize database on startup
init_db()

# Include Stripe payment routes if available
if STRIPE_ENABLED:
    app.include_router(stripe_router)
    print("✓ Stripe payment integration enabled")

# Serve frontend static files
try:
    app.mount("/static", StaticFiles(directory="frontend"), name="static")
    print("✓ Frontend serving enabled")
except (RuntimeError, FileNotFoundError):
    print("⚠ Frontend directory not found. Skipping static file serving.")

# Pricing tiers
TIERS = {
    "free": {
        "name": "Free",
        "limit": 50,  # per month
        "price": 0
    },
    "starter": {
        "name": "Starter",
        "limit": 1000,
        "price": 19
    },
    "pro": {
        "name": "Pro",
        "limit": 10000,
        "price": 49
    },
    "enterprise": {
        "name": "Enterprise",
        "limit": 100000,
        "price": 199
    }
}

def generate_api_key() -> str:
    """Generate a secure API key"""
    return f"bgr_{secrets.token_urlsafe(32)}"

def get_usage_count(api_key: str, days: int = 30) -> int:
    """Get usage count for an API key in the last N days"""
    with get_db() as conn:
        cursor = conn.cursor()
        cutoff_date = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            SELECT COUNT(*) as count FROM usage 
            WHERE api_key = ? AND timestamp > ? AND success = 1
        """, (api_key, cutoff_date))
        
        result = cursor.fetchone()
        return result['count'] if result else 0

def log_usage(api_key: str, success: bool = True, image_size: int = 0):
    """Log API usage"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO usage (api_key, success, image_size)
            VALUES (?, ?, ?)
        """, (api_key, success, image_size))
        conn.commit()

def verify_api_key(api_key: str) -> dict:
    """Verify API key and check usage limits"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM api_keys WHERE key = ? AND is_active = 1
        """, (api_key,))
        
        key_data = cursor.fetchone()
        
        if not key_data:
            raise HTTPException(status_code=401, detail="Invalid or inactive API key")
        
        tier = key_data['tier']
        usage_count = get_usage_count(api_key)
        limit = TIERS[tier]['limit']
        
        if usage_count >= limit:
            raise HTTPException(
                status_code=429, 
                detail=f"Monthly limit exceeded. Used {usage_count}/{limit} requests."
            )
        
        return {
            "tier": tier,
            "usage": usage_count,
            "limit": limit,
            "remaining": limit - usage_count
        }

async def get_api_key_from_header(x_api_key: Optional[str] = Header(None)) -> str:
    """Extract and validate API key from header"""
    if not x_api_key:
        raise HTTPException(
            status_code=401, 
            detail="API key required. Include 'X-API-Key' in headers."
        )
    return x_api_key

@app.get("/")
async def root():
    """Serve the landing page or API info"""
    try:
        return FileResponse("frontend/index.html")
    except FileNotFoundError:
        # Fallback to API info if frontend not available
        return {
            "message": "Background Removal API",
            "version": "1.0.0",
            "docs": "/docs",
            "endpoints": {
                "remove_bg": "/remove-bg",
                "create_key": "/create-key",
                "usage": "/usage",
                "payments": "/payments" if STRIPE_ENABLED else "disabled"
            }
        }

@app.get("/api")
async def api_info():
    """API information endpoint"""
    return {
        "message": "Background Removal API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "remove_bg": "/remove-bg",
            "create_key": "/create-key",
            "usage": "/usage",
            "payments": "/payments" if STRIPE_ENABLED else "disabled"
        }
    }

@app.post("/create-key")
async def create_api_key(tier: str = "free"):
    """
    Create a new API key
    
    Tiers:
    - free: 50 requests/month
    - starter: 1,000 requests/month ($19/month)
    - pro: 10,000 requests/month ($49/month)
    - enterprise: 100,000 requests/month ($199/month)
    """
    if tier not in TIERS:
        raise HTTPException(status_code=400, detail=f"Invalid tier. Choose from: {', '.join(TIERS.keys())}")
    
    api_key = generate_api_key()
    
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO api_keys (key, tier)
            VALUES (?, ?)
        """, (api_key, tier))
        conn.commit()
    
    return {
        "api_key": api_key,
        "tier": tier,
        "limit": TIERS[tier]['limit'],
        "price": TIERS[tier]['price'],
        "message": "Store this key securely. You won't be able to see it again."
    }

@app.get("/usage")
async def get_usage(api_key: str = Depends(get_api_key_from_header)):
    """Get usage statistics for your API key"""
    key_info = verify_api_key(api_key)
    
    return {
        "api_key": api_key[:10] + "...",
        "tier": key_info['tier'],
        "usage_this_month": key_info['usage'],
        "limit": key_info['limit'],
        "remaining": key_info['remaining'],
        "percentage_used": round((key_info['usage'] / key_info['limit']) * 100, 2)
    }

@app.post("/remove-bg")
async def remove_background(
    file: UploadFile = File(...),
    api_key: str = Depends(get_api_key_from_header),
    output_format: str = "png"
):
    """
    Remove background from an image
    
    Parameters:
    - file: Image file (JPEG, PNG, WebP)
    - output_format: Output format (png or webp)
    
    Headers:
    - X-API-Key: Your API key
    
    Returns:
    - Image with transparent background
    """
    
    # Verify API key and check limits
    key_info = verify_api_key(api_key)
    
    # Validate file type
    allowed_types = ["image/jpeg", "image/jpg", "image/png", "image/webp"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid file type. Allowed: {', '.join(allowed_types)}"
        )
    
    # Validate output format
    if output_format not in ["png", "webp"]:
        raise HTTPException(status_code=400, detail="Output format must be 'png' or 'webp'")
    
    try:
        # Read and process image
        image_data = await file.read()
        image_size = len(image_data)
        
        # Check file size (max 10MB)
        max_size = 10 * 1024 * 1024  # 10MB
        if image_size > max_size:
            raise HTTPException(
                status_code=400, 
                detail=f"File too large. Max size: {max_size / (1024*1024)}MB"
            )
        
        # Open image
        input_image = Image.open(io.BytesIO(image_data))
        
        # Remove background
        output_image = remove(input_image)
        
        # Convert to bytes
        output_buffer = io.BytesIO()
        output_image.save(output_buffer, format=output_format.upper())
        output_buffer.seek(0)
        
        # Log successful usage
        log_usage(api_key, success=True, image_size=image_size)
        
        # Return processed image
        return StreamingResponse(
            output_buffer,
            media_type=f"image/{output_format}",
            headers={
                "X-Usage-Remaining": str(key_info['remaining'] - 1),
                "X-Usage-Limit": str(key_info['limit'])
            }
        )
        
    except Exception as e:
        # Log failed usage
        log_usage(api_key, success=False, image_size=0)
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.get("/pricing")
async def get_pricing():
    """Get pricing information for all tiers"""
    return {
        "tiers": TIERS,
        "currency": "USD",
        "billing": "Monthly"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
