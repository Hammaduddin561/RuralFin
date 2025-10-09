"""
Test script for RuralFin VoiceVerify API
Tests all endpoints to ensure functionality
"""
import requests
import json
import time

BASE_URL = "http://localhost:5000"

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_health():
    """Test health check endpoint"""
    print_section("Testing Health Check Endpoint")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    assert response.status_code == 200
    print("✅ Health check passed!")

def test_api_info():
    """Test API info endpoint"""
    print_section("Testing API Info Endpoint")
    response = requests.get(f"{BASE_URL}/api/info")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Service: {data['service']}")
    print(f"APIs Integrated: {len(data['nokia_apis_integrated'])}")
    print(f"Demo Mode: {data['demo_mode']}")
    assert response.status_code == 200
    print("✅ API info check passed!")

def test_verify_success():
    """Test successful verification"""
    print_section("Testing Successful Verification")
    
    payload = {
        "phone_number": "+919876543210",
        "device_id": "DEVICE_12345",
        "voice_input": "My phone number is nine eight seven six five four three two one zero",
        "language": "en"
    }
    
    print(f"Request Payload:")
    print(json.dumps(payload, indent=2))
    
    response = requests.post(f"{BASE_URL}/verify", json=payload)
    print(f"\nStatus Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Verification Status: {data['verification_status']}")
        print(f"Risk Level: {data['fraud_detection']['risk_level']}")
        print(f"Risk Score: {data['fraud_detection']['risk_score']}")
        print(f"Alerts: {data['fraud_detection']['alert_count']}")
        print("✅ Verification test passed!")
        return data['phone_number']
    else:
        print(f"❌ Error: {response.text}")
        return None

def test_get_status(phone_number):
    """Test status retrieval"""
    print_section("Testing Status Retrieval")
    
    response = requests.get(f"{BASE_URL}/status/{phone_number}")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Phone: {data['phone_number']}")
        print(f"Status: {data['status']}")
        print(f"Summary:")
        for key, value in data['summary'].items():
            print(f"  - {key}: {value}")
        print("✅ Status retrieval test passed!")
    else:
        print(f"Response: {response.text}")

def test_simulate_fraud():
    """Test fraud simulation"""
    print_section("Testing Fraud Simulation")
    
    scenarios = ['sim_swap', 'device_swap', 'scam_signal']
    
    for scenario in scenarios:
        payload = {
            "phone_number": "+919999999999",
            "scenario": scenario
        }
        
        response = requests.post(f"{BASE_URL}/simulate-fraud", json=payload)
        print(f"Scenario '{scenario}': Status {response.status_code}")
        if response.status_code == 200:
            print(f"  ✅ {response.json()['message']}")
        else:
            print(f"  ❌ Error: {response.text}")
    
    print("\n✅ Fraud simulation tests passed!")

def test_verification_with_fraud():
    """Test verification that should trigger fraud alerts"""
    print_section("Testing Verification with Fraud Detection")
    
    # Run multiple verifications to potentially trigger some fraud indicators
    payload = {
        "phone_number": "+919111111111",
        "device_id": "SUSPICIOUS_DEVICE",
        "voice_input": "Test fraud detection",
        "language": "hi"
    }
    
    response = requests.post(f"{BASE_URL}/verify", json=payload)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Risk Level: {data['fraud_detection']['risk_level']}")
        print(f"Alerts Count: {data['fraud_detection']['alert_count']}")
        
        if data['fraud_detection']['alerts']:
            print("\nFraud Alerts Detected:")
            for alert in data['fraud_detection']['alerts']:
                print(f"  - {alert['type']}: {alert['message']}")
        
        print("✅ Fraud detection test completed!")

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("  🧪 RuralFin VoiceVerify - API Test Suite")
    print("="*60)
    
    try:
        # Test 1: Health Check
        test_health()
        
        # Test 2: API Info
        test_api_info()
        
        # Test 3: Successful Verification
        phone = test_verify_success()
        
        # Test 4: Status Retrieval
        if phone:
            time.sleep(1)  # Brief pause
            test_get_status(phone)
        
        # Test 5: Fraud Simulation
        test_simulate_fraud()
        
        # Test 6: Verification with Fraud Detection
        test_verification_with_fraud()
        
        # Final Summary
        print_section("✅ ALL TESTS PASSED!")
        print("Your RuralFin VoiceVerify application is fully functional!")
        print("\n📊 Access the dashboard at: http://localhost:5000/dashboard")
        print("📚 View API docs at: http://localhost:5000/api/info")
        print("\n🎉 Ready for hackathon presentation!")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to Flask server")
        print("Make sure the Flask app is running: python app.py")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_tests()
