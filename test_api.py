#!/usr/bin/env python3
"""
Test script for Background Removal API
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_create_api_key():
    """Test API key creation"""
    print("\n1️⃣  Creating API Key...")
    response = requests.post(f"{BASE_URL}/create-key?tier=free")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ API Key created: {data['api_key']}")
        print(f"   Tier: {data['tier']}")
        print(f"   Limit: {data['limit']} requests/month")
        return data['api_key']
    else:
        print(f"❌ Failed to create key: {response.text}")
        return None

def test_pricing():
    """Test pricing endpoint"""
    print("\n2️⃣  Fetching Pricing...")
    response = requests.get(f"{BASE_URL}/pricing")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Pricing Tiers:")
        for tier, info in data['tiers'].items():
            print(f"   {tier.upper()}: {info['limit']} requests/month - ${info['price']}")
    else:
        print(f"❌ Failed to get pricing: {response.text}")

def test_remove_background(api_key, image_path="test_image.jpg"):
    """Test background removal"""
    print(f"\n3️⃣  Removing Background from {image_path}...")
    
    try:
        with open(image_path, "rb") as f:
            files = {"file": f}
            headers = {"X-API-Key": api_key}
            data = {"output_format": "png"}
            
            response = requests.post(
                f"{BASE_URL}/remove-bg",
                headers=headers,
                files=files,
                data=data
            )
            
            if response.status_code == 200:
                output_path = "output_no_bg.png"
                with open(output_path, "wb") as out:
                    out.write(response.content)
                
                remaining = response.headers.get("X-Usage-Remaining")
                limit = response.headers.get("X-Usage-Limit")
                
                print(f"✅ Background removed successfully!")
                print(f"   Saved to: {output_path}")
                print(f"   Remaining: {remaining}/{limit} requests")
            else:
                print(f"❌ Failed: {response.text}")
    
    except FileNotFoundError:
        print(f"❌ Image file '{image_path}' not found")
        print(f"   Please provide a test image or update the path")

def test_usage(api_key):
    """Test usage endpoint"""
    print("\n4️⃣  Checking Usage Statistics...")
    
    headers = {"X-API-Key": api_key}
    response = requests.get(f"{BASE_URL}/usage", headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Usage Stats:")
        print(f"   Tier: {data['tier']}")
        print(f"   Used: {data['usage_this_month']}/{data['limit']}")
        print(f"   Remaining: {data['remaining']}")
        print(f"   Percentage: {data['percentage_used']}%")
    else:
        print(f"❌ Failed to get usage: {response.text}")

def test_health():
    """Test health endpoint"""
    print("\n5️⃣  Health Check...")
    response = requests.get(f"{BASE_URL}/health")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ API Status: {data['status']}")
        print(f"   Timestamp: {data['timestamp']}")
    else:
        print(f"❌ Health check failed")

def main():
    """Run all tests"""
    print("🧪 Testing Background Removal API")
    print("=" * 50)
    
    # Test health
    test_health()
    
    # Test pricing
    test_pricing()
    
    # Create API key
    api_key = test_create_api_key()
    
    if api_key:
        # Test usage
        test_usage(api_key)
        
        # Test background removal (comment out if no test image)
        # test_remove_background(api_key, "your_image.jpg")
        
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
        print(f"\n🔑 Your API Key: {api_key}")
        print("   Save this key to use the API!")
        print("\n📚 View full docs at: http://localhost:8000/docs")
    else:
        print("\n❌ Tests failed - could not create API key")

if __name__ == "__main__":
    main()
