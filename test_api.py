#!/usr/bin/env python3
"""
Comprehensive API Testing Script for Fish Disease Detection API
"""

import requests
import json
import sys
from pathlib import Path

BASE_URL = "http://localhost:8000"

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_health_endpoint():
    """Test the health check endpoint"""
    print_section("TEST 1: Health Check Endpoint")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert "status" in data, "Missing 'status' field"
        assert data["status"] == "healthy", f"Expected healthy status, got {data['status']}"
        assert "model_loaded" in data, "Missing 'model_loaded' field"
        assert data["model_loaded"] == True, "Model not loaded"
        assert "num_classes" in data, "Missing 'num_classes' field"
        assert data["num_classes"] == 7, f"Expected 7 classes, got {data['num_classes']}"
        
        print("✅ PASSED: Health endpoint working correctly")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_classes_endpoint():
    """Test the classes endpoint"""
    print_section("TEST 2: Classes Endpoint")
    try:
        response = requests.get(f"{BASE_URL}/classes", timeout=10)
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert "classes" in data, "Missing 'classes' field"
        assert "num_classes" in data, "Missing 'num_classes' field"
        assert len(data["classes"]) == 7, f"Expected 7 classes, got {len(data['classes'])}"
        
        expected_classes = [
            "Bacterial Red disease",
            "Bacterial diseases - Aeromoniasis",
            "Bacterial gill disease",
            "Fungal diseases Saprolegniasis",
            "Healthy Fish",
            "Parasitic diseases",
            "Viral diseases White tail disease"
        ]
        
        for cls in expected_classes:
            assert cls in data["classes"], f"Missing class: {cls}"
        
        print("✅ PASSED: Classes endpoint working correctly")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_root_endpoint():
    """Test the root endpoint serving HTML"""
    print_section("TEST 3: Root Endpoint (HTML)")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type')}")
        print(f"Response Length: {len(response.text)} bytes")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert "text/html" in response.headers.get("content-type", ""), "Expected HTML content"
        assert "<!DOCTYPE html>" in response.text or "<html" in response.text, "Missing HTML structure"
        assert "Fish Disease Detection" in response.text, "Missing app title"
        
        print("✅ PASSED: Root endpoint serving HTML correctly")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_predict_missing_file():
    """Test predict endpoint without file"""
    print_section("TEST 4: Predict Endpoint (Missing File)")
    try:
        response = requests.post(f"{BASE_URL}/predict", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        assert response.status_code == 422, f"Expected 422, got {response.status_code}"
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        print("✅ PASSED: Correctly rejects request without file")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_predict_invalid_file():
    """Test predict endpoint with non-image file"""
    print_section("TEST 5: Predict Endpoint (Invalid File)")
    try:
        files = {"file": ("test.txt", b"This is not an image", "text/plain")}
        response = requests.post(f"{BASE_URL}/predict", files=files, timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"
        
        print("✅ PASSED: Correctly rejects non-image files")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_predict_with_image():
    """Test predict endpoint with a valid image"""
    print_section("TEST 6: Predict Endpoint (With Sample Image)")
    
    # Use the test image file
    test_image_path = Path(__file__).parent / "test_image.png"
    
    if not test_image_path.exists():
        print(f"❌ FAILED: Test image not found at {test_image_path}")
        return False
    
    try:
        with open(test_image_path, 'rb') as f:
            files = {"file": ("test_image.png", f, "image/png")}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=30)
        print(f"Status Code: {response.status_code}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        # Validate response structure
        assert "success" in data, "Missing 'success' field"
        assert "predicted_class" in data, "Missing 'predicted_class' field"
        assert "confidence" in data, "Missing 'confidence' field"
        assert "all_predictions" in data, "Missing 'all_predictions' field"
        assert "message" in data, "Missing 'message' field"
        assert "is_fish" in data, "Missing 'is_fish' field"
        
        assert 0 <= data["confidence"] <= 1, f"Confidence should be between 0-1, got {data['confidence']}"
        assert len(data["all_predictions"]) == 7, f"Expected 7 predictions, got {len(data['all_predictions'])}"
        
        print("✅ PASSED: Prediction endpoint working correctly")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_documentation():
    """Test if OpenAPI documentation is available"""
    print_section("TEST 7: API Documentation")
    try:
        response = requests.get(f"{BASE_URL}/docs", timeout=10)
        print(f"Swagger UI Status: {response.status_code}")
        
        response2 = requests.get(f"{BASE_URL}/redoc", timeout=10)
        print(f"ReDoc Status: {response2.status_code}")
        
        response3 = requests.get(f"{BASE_URL}/openapi.json", timeout=10)
        print(f"OpenAPI Schema Status: {response3.status_code}")
        print(f"OpenAPI Schema: {json.dumps(response3.json(), indent=2)[:500]}...")
        
        assert response.status_code == 200, f"Swagger UI failed: {response.status_code}"
        assert response2.status_code == 200, f"ReDoc failed: {response2.status_code}"
        assert response3.status_code == 200, f"OpenAPI schema failed: {response3.status_code}"
        
        print("✅ PASSED: API documentation available")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  FISH DISEASE DETECTION API - COMPREHENSIVE TEST SUITE")
    print("="*60)
    
    # Check server connectivity
    try:
        requests.get(f"{BASE_URL}/health", timeout=5)
    except requests.exceptions.ConnectionError:
        print(f"❌ ERROR: Cannot connect to server at {BASE_URL}")
        print("Make sure the server is running: uvicorn main:app --host 127.0.0.1 --port 8000")
        sys.exit(1)
    
    # Run tests
    results = []
    results.append(("Health Check", test_health_endpoint()))
    results.append(("Classes", test_classes_endpoint()))
    results.append(("Root Endpoint", test_root_endpoint()))
    results.append(("Predict (Missing File)", test_predict_missing_file()))
    results.append(("Predict (Invalid File)", test_predict_invalid_file()))
    results.append(("Predict (With Image)", test_predict_with_image()))
    results.append(("Documentation", test_documentation()))
    
    # Summary
    print_section("TEST SUMMARY")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:10} - {test_name}")
    
    print(f"\n{'='*60}")
    print(f"Total: {passed}/{total} tests passed")
    print(f"{'='*60}\n")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
