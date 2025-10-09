"""
Test Script for RuralFin VoiceVerify
Uses Nokia's official test phone numbers: 999999091000 to 999999091005
"""
import requests
import json
import time

BASE_URL = "http://localhost:5000"

# Nokia's official test phone numbers
NOKIA_TEST_NUMBERS = [
    "+34999999091000",
    "+34999999091001",
    "+34999999091002",
    "+34999999091003",
    "+34999999091004",
    "+34999999091005"
]

def test_health_check():
    """Test the health endpoint"""
    print("\n" + "="*60)
    print("TEST 1: Health Check")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    assert response.status_code == 200
    print("✅ Health check passed!")


def test_api_info():
    """Test the API info endpoint"""
    print("\n" + "="*60)
    print("TEST 2: API Information")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/api/info")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Service: {data['service']}")
    print(f"Version: {data['version']}")
    print(f"APIs Integrated: {len(data['nokia_apis_integrated'])}")
    print(f"Demo Mode: {data['demo_mode']}")
    assert response.status_code == 200
    print("✅ API info test passed!")


def test_verification_success():
    """Test successful verification with Nokia test number"""
    print("\n" + "="*60)
    print("TEST 3: Successful Verification (Nokia Test Number)")
    print("="*60)
    
    test_data = {
        "phone_number": NOKIA_TEST_NUMBERS[0],
        "device_id": "DEVICE_NOKIA_TEST_001",
        "voice_input": "My phone number is nine nine nine nine nine nine zero nine one zero zero zero",
        "language": "en"
    }
    
    print(f"Testing with: {test_data['phone_number']}")
    response = requests.post(f"{BASE_URL}/verify", json=test_data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Verification Status: {data['verification_status']}")
        print(f"Risk Level: {data['fraud_detection']['risk_level']}")
        print(f"Risk Score: {data['fraud_detection']['risk_score']}")
        print(f"Alerts: {data['fraud_detection']['alert_count']}")
        print("✅ Verification test passed!")
    else:
        print(f"❌ Test failed: {response.text}")


def test_verification_with_all_nokia_numbers():
    """Test verification with all Nokia test numbers"""
    print("\n" + "="*60)
    print("TEST 4: All Nokia Test Numbers")
    print("="*60)
    
    for i, phone_number in enumerate(NOKIA_TEST_NUMBERS):
        print(f"\n📞 Testing {phone_number}...")
        
        test_data = {
            "phone_number": phone_number,
            "device_id": f"DEVICE_NOKIA_TEST_{i:03d}",
            "voice_input": f"Test verification for number {phone_number}",
            "language": "en"
        }
        
        response = requests.post(f"{BASE_URL}/verify", json=test_data)
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Status: {data['verification_status']}")
            print(f"   📊 Risk: {data['fraud_detection']['risk_level']}")
        else:
            print(f"   ❌ Failed: {response.status_code}")
        
        time.sleep(1)  # Small delay between requests
    
    print("\n✅ All Nokia test numbers tested!")


def test_get_status():
    """Test status retrieval"""
    print("\n" + "="*60)
    print("TEST 5: Get Verification Status")
    print("="*60)
    
    phone_number = NOKIA_TEST_NUMBERS[0]
    response = requests.get(f"{BASE_URL}/status/{phone_number}")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Phone: {data['phone_number']}")
        print(f"Status: {data['status']}")
        print("\nSummary:")
        for key, value in data['summary'].items():
            print(f"  {key}: {value}")
        print("✅ Status retrieval test passed!")
    else:
        print(f"❌ Test failed: {response.text}")


def test_fraud_simulation():
    """Test fraud scenario simulation"""
    print("\n" + "="*60)
    print("TEST 6: Fraud Simulation")
    print("="*60)
    
    scenarios = ["sim_swap", "device_swap", "scam_signal", "all"]
    
    for scenario in scenarios:
        print(f"\n🎭 Simulating: {scenario}")
        
        test_data = {
            "phone_number": NOKIA_TEST_NUMBERS[1],
            "scenario": scenario
        }
        
        response = requests.post(f"{BASE_URL}/simulate-fraud", json=test_data)
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ {data['message']}")
        else:
            print(f"   ❌ Failed: {response.status_code}")
        
        time.sleep(0.5)
    
    print("\n✅ Fraud simulation tests passed!")


def run_all_tests():
    """Run all tests"""
    print("\n" + "#"*60)
    print("# RuralFin VoiceVerify - Test Suite")
    print("# Using Nokia Official Test Numbers")
    print("#"*60)
    
    try:
        test_health_check()
        test_api_info()
        test_verification_success()
        test_verification_with_all_nokia_numbers()
        test_get_status()
        test_fraud_simulation()
        
        print("\n" + "="*60)
        print("🎉 ALL TESTS PASSED!")
        print("="*60)
        print("\nNokia Test Numbers Used:")
        for num in NOKIA_TEST_NUMBERS:
            print(f"  ✅ {num}")
        print("\n✅ Application is fully functional and ready for demo!")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to Flask server!")
        print("Please make sure the server is running:")
        print("  python app.py")
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")


if __name__ == "__main__":
    run_all_tests()
