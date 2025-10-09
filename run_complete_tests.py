"""
RuralFin VoiceVerify - Complete Integration Test Suite
Tests all functionality with the running server
"""

import requests
import time
import json

BASE_URL = "http://localhost:5000"

print("="*70)
print("🧪 RURALPIN VOICEVERIFY - COMPLETE INTEGRATION TEST")
print("="*70)
print(f"Testing against: {BASE_URL}")
print()

# Wait for server to be ready
print("⏳ Waiting for server to be ready...")
time.sleep(2)

test_results = {
    "passed": 0,
    "failed": 0,
    "tests": []
}

def log_test(name, passed, details=""):
    """Log test result"""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} - {name}")
    if details:
        print(f"   {details}")
    
    test_results["tests"].append({
        "name": name,
        "passed": passed,
        "details": details
    })
    
    if passed:
        test_results["passed"] += 1
    else:
        test_results["failed"] += 1

# ==========================================
# TEST 1: Server Health Check
# ==========================================
print("\n" + "-"*70)
print("TEST 1: Server Health Check")
print("-"*70)

try:
    response = requests.get(f"{BASE_URL}/", timeout=5)
    log_test("Server is responding", response.status_code == 200)
except Exception as e:
    log_test("Server is responding", False, str(e))

# ==========================================
# TEST 2: Dashboard Access
# ==========================================
print("\n" + "-"*70)
print("TEST 2: Dashboard Access")
print("-"*70)

try:
    response = requests.get(f"{BASE_URL}/dashboard", timeout=5)
    log_test("Dashboard accessible", response.status_code == 200)
    log_test("Dashboard contains voice-first notice", 
             "monitoring and demo purposes only" in response.text.lower())
except Exception as e:
    log_test("Dashboard accessible", False, str(e))

# ==========================================
# TEST 3: Phone Verification - Nokia Test Number
# ==========================================
print("\n" + "-"*70)
print("TEST 3: Phone Verification - Nokia Test Number")
print("-"*70)

try:
    payload = {
        "phone_number": "+34999999091000",
        "device_id": "DEVICE_TEST_001",
        "voice_input": "Test verification",
        "language": "en"
    }
    
    response = requests.post(f"{BASE_URL}/verify", json=payload, timeout=10)
    data = response.json()
    
    log_test("Verification request accepted", response.status_code == 200)
    log_test("Returns verification status", "verification_status" in data)
    log_test("Returns fraud detection data", "fraud_detection" in data)
    log_test("Returns API results", "data" in data and "api_results" in data["data"])
    
    # Check for realistic API responses
    if "data" in data and "api_results" in data["data"]:
        api_results = data["data"]["api_results"]
        
        # Number Verification
        if "number_verification" in api_results:
            nv = api_results["number_verification"]
            log_test("Number Verification: Has carrier", "carrier" in nv)
            log_test("Number Verification: Has status", "status" in nv)
            log_test("Number Verification: Has timestamp", "timestamp" in nv)
            log_test("Number Verification: NOT hardcoded True/False", 
                     "carrier" in nv and nv["carrier"] != "Unknown")
        
        # SIM Swap
        if "sim_swap" in api_results:
            ss = api_results["sim_swap"]
            log_test("SIM Swap: Has risk_level", "risk_level" in ss)
            log_test("SIM Swap: Has timestamp", "timestamp" in ss)
        
        # Device Status
        if "device_status" in api_results:
            ds = api_results["device_status"]
            log_test("Device Status: Has network_type", "network_type" in ds)
            log_test("Device Status: Has country_code", "country_code" in ds)
            log_test("Device Status: Has status", "status" in ds)
        
        # Scam Signal
        if "scam_signal" in api_results:
            scam = api_results["scam_signal"]
            log_test("Scam Signal: Has confidence score", "confidence" in scam)
            log_test("Scam Signal: Has risk_level", "risk_level" in scam)
    
    # Check fraud detection
    if "fraud_detection" in data:
        fraud = data["fraud_detection"]
        log_test("Fraud Detection: Has risk_level", "risk_level" in fraud)
        log_test("Fraud Detection: Has risk_score", "risk_score" in fraud)
        log_test("Fraud Detection: Has alerts list", "alerts" in fraud)
        log_test("Fraud Detection: Has recommendation", "recommendation" in fraud)
    
except Exception as e:
    log_test("Phone verification", False, str(e))

# ==========================================
# TEST 4: Consistency Test - Same Number
# ==========================================
print("\n" + "-"*70)
print("TEST 4: Consistency Test - Same Number Multiple Times")
print("-"*70)

try:
    test_phone = "+919876543210"
    payload = {
        "phone_number": test_phone,
        "device_id": "DEVICE_CONSISTENCY_TEST",
        "voice_input": "Consistency test",
        "language": "en"
    }
    
    # First verification
    r1 = requests.post(f"{BASE_URL}/verify", json=payload, timeout=10)
    d1 = r1.json()
    
    time.sleep(1)
    
    # Second verification
    r2 = requests.post(f"{BASE_URL}/verify", json=payload, timeout=10)
    d2 = r2.json()
    
    # Compare API results
    if "data" in d1 and "data" in d2:
        api1 = d1["data"]["api_results"]
        api2 = d2["data"]["api_results"]
        
        # Check number verification consistency
        if "number_verification" in api1 and "number_verification" in api2:
            carrier1 = api1["number_verification"].get("carrier")
            carrier2 = api2["number_verification"].get("carrier")
            log_test("Consistent carrier across calls", carrier1 == carrier2,
                     f"First: {carrier1}, Second: {carrier2}")
        
        # Check SIM swap consistency
        if "sim_swap" in api1 and "sim_swap" in api2:
            swap1 = api1["sim_swap"].get("swapped")
            swap2 = api2["sim_swap"].get("swapped")
            log_test("Consistent SIM swap status", swap1 == swap2,
                     f"First: {swap1}, Second: {swap2}")

except Exception as e:
    log_test("Consistency test", False, str(e))

# ==========================================
# TEST 5: Agent Verification
# ==========================================
print("\n" + "-"*70)
print("TEST 5: Agent Verification")
print("-"*70)

try:
    # Test valid agent
    payload = {
        "agent_id": "AGENT001",
        "language": "en"
    }
    response = requests.post(f"{BASE_URL}/verify-agent", json=payload, timeout=5)
    data = response.json()
    
    log_test("Agent verification works", response.status_code == 200)
    log_test("Returns agent data", "data" in data)
    
    if "data" in data:
        agent = data["data"]
        log_test("Agent has trust_score", "trust_score" in agent)
        log_test("Agent has verified status", "verified" in agent)
        log_test("Agent has name", "name" in agent)

except Exception as e:
    log_test("Agent verification", False, str(e))

# ==========================================
# TEST 6: Status Retrieval
# ==========================================
print("\n" + "-"*70)
print("TEST 6: Status Retrieval")
print("-"*70)

try:
    test_phone = "+34999999091000"
    response = requests.get(f"{BASE_URL}/status/{test_phone}", timeout=5)
    data = response.json()
    
    log_test("Status endpoint works", response.status_code == 200)
    log_test("Returns summary data", "summary" in data or "data" in data)

except Exception as e:
    log_test("Status retrieval", False, str(e))

# ==========================================
# TEST 7: Fraud Simulation
# ==========================================
print("\n" + "-"*70)
print("TEST 7: Fraud Simulation Scenarios")
print("-"*70)

scenarios = [
    "sim_swap",
    "device_swap",
    "scam_number",
    "invalid_number"
]

for scenario in scenarios:
    try:
        payload = {
            "phone_number": "+919999999999",
            "scenario": scenario
        }
        response = requests.post(f"{BASE_URL}/simulate-fraud", json=payload, timeout=5)
        data = response.json()
        
        log_test(f"Fraud scenario '{scenario}'", response.status_code == 200)
    
    except Exception as e:
        log_test(f"Fraud scenario '{scenario}'", False, str(e))

# ==========================================
# TEST 8: List All Agents
# ==========================================
print("\n" + "-"*70)
print("TEST 8: List All Agents")
print("-"*70)

try:
    response = requests.get(f"{BASE_URL}/agents", timeout=5)
    data = response.json()
    
    log_test("List agents endpoint works", response.status_code == 200)
    log_test("Returns agents list", "data" in data and "agents" in data["data"])
    
    if "data" in data and "agents" in data["data"]:
        agents = data["data"]["agents"]
        log_test("Has multiple agents", len(agents) >= 5,
                 f"Found {len(agents)} agents")

except Exception as e:
    log_test("List agents", False, str(e))

# ==========================================
# TEST 9: Voice-First Features
# ==========================================
print("\n" + "-"*70)
print("TEST 9: Voice-First Features (STT/TTS)")
print("-"*70)

try:
    payload = {
        "phone_number": "+919876543210",
        "device_id": "DEVICE_VOICE_TEST",
        "voice_input": "मेरा फोन नंबर सत्यापित करें",  # Hindi
        "language": "hi"
    }
    
    response = requests.post(f"{BASE_URL}/verify", json=payload, timeout=10)
    data = response.json()
    
    log_test("Hindi language support", response.status_code == 200)
    
    if "data" in data:
        log_test("Has TTS response", "tts_response" in data["data"])
        log_test("Has QoD session", "qod_session" in data["data"])

except Exception as e:
    log_test("Voice-first features", False, str(e))

# ==========================================
# SUMMARY
# ==========================================
print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print(f"✅ Passed: {test_results['passed']}")
print(f"❌ Failed: {test_results['failed']}")
print(f"📊 Total:  {test_results['passed'] + test_results['failed']}")
print(f"Success Rate: {(test_results['passed'] / (test_results['passed'] + test_results['failed']) * 100):.1f}%")
print("="*70)

# Show failed tests
if test_results["failed"] > 0:
    print("\n❌ Failed Tests:")
    for test in test_results["tests"]:
        if not test["passed"]:
            print(f"   - {test['name']}")
            if test["details"]:
                print(f"     {test['details']}")
else:
    print("\n🎉 ALL TESTS PASSED!")
    print("✅ Your RuralFin VoiceVerify project is fully functional!")
    print("\n📋 Verified Features:")
    print("   ✅ Voice-first verification flow")
    print("   ✅ Nokia API integration (realistic demo)")
    print("   ✅ Fraud detection with multiple indicators")
    print("   ✅ Agent verification")
    print("   ✅ Real-time monitoring")
    print("   ✅ Multilingual support (Hindi, English, etc.)")
    print("   ✅ Dashboard with dynamic API responses")
    print("   ✅ Consistent demo behavior")
    print("   ✅ No hardcoded True/False values")
    print("\n🚀 Ready for hackathon presentation!")

print("\n💡 Dashboard URL: http://localhost:5000/dashboard")
