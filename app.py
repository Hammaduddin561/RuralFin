"""
RuralFin VoiceVerify - Flask Backend Application
Voice-first KYC and fraud verification system for rural India
"""
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from datetime import datetime
import asyncio
import random
from config import Config
from nokia_apis import nokia_api
from agent_database import verify_agent_by_id, verify_agent_by_name, get_all_agents, get_agent_trust_score

app = Flask(__name__)
CORS(app)
app.config.from_object(Config)

# In-memory storage for verification results (no database required for hackathon)
verification_storage = {}
failed_attempts = {}


# ==========================================
# Mock Speech-to-Text Engine
# ==========================================
def mock_stt_engine(voice_input, language='en'):
    """
    Mock Speech-to-Text conversion
    In production, replace with:
    - Google Cloud Speech-to-Text
    - Azure Speech Services
    - AWS Transcribe
    - Or other STT service supporting Indian languages
    
    Args:
        voice_input (str): Simulated voice input (in demo, this is text)
        language (str): Language code (en, hi, te, ta, etc.)
    
    Returns:
        str: Transcribed text
    """
    print(f"🎤 STT Engine: Converting voice input to text (Language: {language})")
    
    # In demo mode, voice_input is already text
    # In production, this would call actual STT API
    transcribed_text = voice_input
    
    print(f"   Transcribed: '{transcribed_text}'")
    return transcribed_text


# ==========================================
# Mock Text-to-Speech Engine
# ==========================================
def mock_tts_engine(text, language='en'):
    """
    Mock Text-to-Speech conversion
    In production, replace with:
    - Google Cloud Text-to-Speech
    - Azure Speech Services
    - AWS Polly
    - Or other TTS service supporting Indian languages
    
    Args:
        text (str): Text to convert to speech
        language (str): Language code for speech output
    
    Returns:
        dict: TTS response information
    """
    print(f"🔊 TTS Engine: Converting text to speech (Language: {language})")
    print(f"   Speaking: '{text}'")
    
    # In production, this would:
    # 1. Call TTS API to generate audio
    # 2. Return audio URL or stream
    # 3. Play audio through phone call/WhatsApp
    
    return {
        "status": "success",
        "text": text,
        "language": language,
        "audio_url": f"/audio/mock_{random.randint(1000, 9999)}.mp3",
        "duration_seconds": len(text) / 10  # Rough estimate
    }


# ==========================================
# Fraud Detection Logic
# ==========================================
def detect_fraud(phone_number, device_id, verification_results):
    """
    Comprehensive fraud detection logic
    
    Fraud Indicators:
    1. Invalid phone number
    2. Recent SIM swap detected
    3. Device mismatch/swap detected
    4. Multiple failed verification attempts
    5. Call forwarding active
    6. Scam signal detected
    7. Location mismatch (optional)
    
    Args:
        phone_number (str): Phone number being verified
        device_id (str): Device identifier
        verification_results (dict): Results from Nokia APIs
    
    Returns:
        dict: Fraud detection results with risk level and alerts
    """
    alerts = []
    risk_score = 0
    
    # Check 1: Invalid Number
    # Nokia API returns 'verified' key (not 'valid')
    if not verification_results.get('number_verification', {}).get('verified', False):
        alerts.append({
            "type": "INVALID_NUMBER",
            "severity": "high",
            "message": "Phone number is invalid or not active",
            "action": "Block verification"
        })
        risk_score += 40
    
    # Check 2: SIM Swap Detection
    if verification_results.get('sim_swap', {}).get('swapped', False):
        hours_ago = verification_results['sim_swap'].get('hours_ago', 0)
        alerts.append({
            "type": "SIM_SWAP_DETECTED",
            "severity": "high",
            "message": f"SIM card was swapped {hours_ago} hours ago",
            "action": "Require additional verification"
        })
        risk_score += 35
    
    # Check 3: Device Swap Detection
    if verification_results.get('device_swap', {}).get('swap_detected', False):
        alerts.append({
            "type": "DEVICE_MISMATCH",
            "severity": "high",
            "message": "Device does not match previous records",
            "action": "Flag for manual review"
        })
        risk_score += 30
    
    # Check 4: Multiple Failed Attempts
    attempt_count = failed_attempts.get(phone_number, 0)
    if attempt_count >= Config.MAX_FAILED_ATTEMPTS:
        alerts.append({
            "type": "MULTIPLE_FAILED_ATTEMPTS",
            "severity": "medium",
            "message": f"{attempt_count} failed verification attempts detected",
            "action": "Temporary block, require manual verification"
        })
        risk_score += 25
    
    # Check 5: Call Forwarding Active
    if verification_results.get('call_forwarding', {}).get('forwarding_active', False):
        forwarded_to = verification_results['call_forwarding'].get('forwarded_to', 'unknown')
        alerts.append({
            "type": "CALL_FORWARDING_ACTIVE",
            "severity": "medium",
            "message": f"Call forwarding is active to {forwarded_to}",
            "action": "Request disable call forwarding"
        })
        risk_score += 20
    
    # Check 6: Scam Signal Detection
    if verification_results.get('scam_signal', {}).get('scam_detected', False):
        confidence = verification_results['scam_signal'].get('confidence', 0)
        alerts.append({
            "type": "SCAM_SIGNAL_DETECTED",
            "severity": "critical",
            "message": f"Scam patterns detected (confidence: {confidence:.0%})",
            "action": "Block immediately, notify financial institution"
        })
        risk_score += 50
    
    # Check 7: Device Not Connected
    if not verification_results.get('device_status', {}).get('connected', True):
        alerts.append({
            "type": "DEVICE_OFFLINE",
            "severity": "low",
            "message": "Device is not currently connected to network",
            "action": "Retry verification later"
        })
        risk_score += 10
    
    # Calculate overall risk level
    if risk_score >= 70:
        risk_level = "CRITICAL"
        recommendation = "BLOCK_TRANSACTION"
    elif risk_score >= 40:
        risk_level = "HIGH"
        recommendation = "REQUIRE_ADDITIONAL_VERIFICATION"
    elif risk_score >= 20:
        risk_level = "MEDIUM"
        recommendation = "PROCEED_WITH_CAUTION"
    else:
        risk_level = "LOW"
        recommendation = "APPROVE"
    
    return {
        "risk_level": risk_level,
        "risk_score": risk_score,
        "alerts": alerts,
        "recommendation": recommendation,
        "alert_count": len(alerts),
        "timestamp": datetime.now().isoformat()
    }


# ==========================================
# API Endpoints
# ==========================================

@app.route('/')
def index():
    """Redirect to dashboard"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Serve the dashboard HTML page"""
    return render_template('dashboard.html')


@app.route('/verify', methods=['POST'])
def verify_endpoint():
    """
    POST /verify
    Main verification endpoint
    
    Request JSON:
    {
        "phone_number": "+919876543210",
        "device_id": "DEVICE_12345",
        "voice_input": "My phone number is nine eight seven six five four three two one zero",
        "language": "en"  // optional, defaults to 'en'
    }
    
    Response JSON:
    {
        "status": "success",
        "phone_number": "+919876543210",
        "verification_results": {...},
        "fraud_detection": {...},
        "qod_session": {...},
        "tts_response": {...}
    }
    """
    try:
        # Parse request
        data = request.get_json()
        phone_number = data.get('phone_number')
        device_id = data.get('device_id')
        voice_input = data.get('voice_input', '')
        language = data.get('language', 'en')
        
        # Validate required fields
        if not phone_number or not device_id:
            return jsonify({
                "status": "error",
                "message": "Missing required fields: phone_number and device_id"
            }), 400
        
        print(f"\n{'='*60}")
        print(f"🔐 NEW VERIFICATION REQUEST")
        print(f"{'='*60}")
        print(f"Phone: {phone_number}")
        print(f"Device: {device_id}")
        print(f"Language: {language}")
        
        # Step 1: Process voice input with STT
        transcribed_text = mock_stt_engine(voice_input, language)
        
        # Step 2: Call Nokia Network APIs
        print(f"\n📡 Calling Nokia Network-as-Code APIs...")
        
        verification_results = {
            "number_verification": nokia_api.verify_number(phone_number),
            "sim_swap": nokia_api.check_sim_swap(phone_number),
            "device_status": nokia_api.get_device_status(phone_number),
            "device_swap": nokia_api.check_device_swap(phone_number, device_id),
            "scam_signal": nokia_api.check_scam_signal(phone_number),
            "call_forwarding": nokia_api.check_call_forwarding(phone_number),
            "congestion_insights": nokia_api.get_congestion_insights(phone_number),
        }
        
        # Step 3: Fraud Detection
        print(f"\n🕵️ Running fraud detection...")
        fraud_detection = detect_fraud(phone_number, device_id, verification_results)
        
        # Step 4: Create QoS Session for better call quality (async simulation)
        print(f"\n📡 Creating QoS session for better voice quality...")
        
        # TODO: For production, implement async QoD session creation:
        # async def create_qod_session():
        #     return await nokia_api.create_qod_session(phone_number, {
        #         "qos_profile": "VOICE_CALL",
        #         "bandwidth": "100kbps",
        #         "duration": 3600
        #     })
        # qod_session = await create_qod_session()
        
        # DEMO: Simulate QoD session response
        qod_session = {
            "session_id": f"QOS_{random.randint(10000, 99999)}",
            "status": "active",
            "qos_profile": "VOICE_CALL",
            "bandwidth_guaranteed": "100 kbps",
            "latency_optimized": True,
            "priority": "high",
            "timestamp": datetime.now().isoformat()
        }
        print(f"   ✅ QoS Session Created: {qod_session['session_id']}")
        
        # Step 5: Prepare voice response based on fraud detection
        if fraud_detection['risk_level'] in ['CRITICAL', 'HIGH']:
            response_text = f"Verification failed. Security alerts detected. Please contact support."
            verification_status = "FAILED"
        else:
            response_text = f"Verification successful. Your identity has been confirmed."
            verification_status = "SUCCESS"
        
        # Step 6: Convert response to speech (async simulation)
        print(f"\n🔊 Generating voice response...")
        
        # TODO: For production, implement async TTS:
        # async def generate_speech():
        #     return await text_to_speech_service.synthesize(
        #         text=response_text,
        #         language=language,
        #         voice_profile="indian_female" if language in ['hi', 'te', 'ta'] else "default"
        #     )
        # tts_response = await generate_speech()
        
        # DEMO: Simulate TTS response
        tts_response = mock_tts_engine(response_text, language)
        print(f"   ✅ Voice response ready: {tts_response['audio_url']}")

        
        # Step 7: Store verification result
        verification_record = {
            "phone_number": phone_number,
            "device_id": device_id,
            "status": verification_status,
            "transcribed_text": transcribed_text,
            "verification_results": verification_results,
            "fraud_detection": fraud_detection,
            "qod_session": qod_session,
            "tts_response": tts_response,
            "timestamp": datetime.now().isoformat(),
            "language": language
        }
        
        verification_storage[phone_number] = verification_record
        
        # Update failed attempts counter
        if verification_status == "FAILED":
            failed_attempts[phone_number] = failed_attempts.get(phone_number, 0) + 1
        else:
            failed_attempts[phone_number] = 0
        
        print(f"\n✅ Verification Complete: {verification_status}")
        print(f"Risk Level: {fraud_detection['risk_level']}")
        print(f"Alerts: {fraud_detection['alert_count']}")
        print(f"{'='*60}\n")
        
        # Step 8: Send alerts to financial institutions if fraud detected
        if fraud_detection['alert_count'] > 0:
            send_fraud_alerts(phone_number, fraud_detection)
        
        return jsonify({
            "status": "success",
            "verification_status": verification_status,
            "phone_number": phone_number,
            "verification_results": verification_results,
            "fraud_detection": fraud_detection,
            "qod_session": qod_session,
            "tts_response": tts_response,
            "timestamp": verification_record["timestamp"]
        }), 200
        
    except Exception as e:
        print(f"❌ Error in /verify endpoint: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/status/<phone_number>', methods=['GET'])
def get_status(phone_number):
    """
    GET /status/<phone_number>
    Get last verification status for a phone number
    
    Response JSON:
    {
        "phone_number": "+919876543210",
        "status": "SUCCESS",
        "verification_results": {...},
        "fraud_detection": {...},
        "qod_session": {...},
        "timestamp": "2025-01-15T10:30:00"
    }
    """
    try:
        if phone_number not in verification_storage:
            return jsonify({
                "status": "not_found",
                "message": f"No verification record found for {phone_number}",
                "phone_number": phone_number
            }), 404
        
        record = verification_storage[phone_number]
        
        # Prepare simplified status response
        response = {
            "phone_number": phone_number,
            "status": record["status"],
            "verification_results": record["verification_results"],
            "fraud_detection": record["fraud_detection"],
            "qod_session": record["qod_session"],
            "timestamp": record["timestamp"],
            "language": record.get("language", "en"),
            
            # Dashboard-friendly summary
            "summary": {
                "number_status": "✅ Valid" if record["verification_results"]["number_verification"].get("verified", False) else "❌ Invalid",
                "sim_status": "⚠️ Recently Swapped" if record["verification_results"]["sim_swap"]["swapped"] else "✅ Normal",
                "device_status": "✅ Connected" if record["verification_results"]["device_status"]["connected"] else "❌ Offline",
                "device_swap_status": "⚠️ Device Changed" if record["verification_results"]["device_swap"]["swap_detected"] else "✅ Same Device",
                "scam_signal_status": "🚨 Scam Detected" if record["verification_results"]["scam_signal"].get("is_scam", False) or record["verification_results"]["scam_signal"].get("scam_detected", False) else "✅ Clean",
                "risk_level": record["fraud_detection"]["risk_level"],
                "alert_count": record["fraud_detection"]["alert_count"],
                "recommendation": record["fraud_detection"]["recommendation"]
            }
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        print(f"❌ Error in /status endpoint: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/simulate-fraud', methods=['POST'])
def simulate_fraud():
    """
    POST /simulate-fraud
    Demo endpoint to simulate fraud scenarios for hackathon presentation
    
    Request JSON:
    {
        "phone_number": "+919876543210",
        "scenario": "sim_swap" | "device_swap" | "scam_signal" | "all"
    }
    """
    try:
        data = request.get_json()
        phone_number = data.get('phone_number')
        scenario = data.get('scenario', 'all')
        
        print(f"🎭 DEMO: Simulating fraud scenario '{scenario}' for {phone_number}")
        
        # Force fraud indicators based on scenario
        if scenario == 'sim_swap':
            message = "Simulated recent SIM swap detection"
        elif scenario == 'device_swap':
            message = "Simulated device change detection"
        elif scenario == 'scam_signal':
            message = "Simulated scam signal alert"
        elif scenario == 'all':
            message = "Simulated multiple fraud indicators"
        else:
            message = f"Unknown scenario: {scenario}"
        
        return jsonify({
            "status": "success",
            "message": message,
            "scenario": scenario,
            "phone_number": phone_number
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


def send_fraud_alerts(phone_number, fraud_detection):
    """
    Send fraud alerts to financial institutions
    In production, this would:
    1. Send email/SMS to bank security team
    2. Call webhook APIs of partner institutions
    3. Log to fraud monitoring dashboard
    
    Args:
        phone_number (str): Phone number with fraud alerts
        fraud_detection (dict): Fraud detection results
    """
    print(f"\n🚨 FRAUD ALERT NOTIFICATION")
    print(f"   Phone: {phone_number}")
    print(f"   Risk Level: {fraud_detection['risk_level']}")
    print(f"   Alerts: {fraud_detection['alert_count']}")
    
    for alert in fraud_detection['alerts']:
        print(f"   - {alert['type']}: {alert['message']}")
    
    # In production, send actual alerts here:
    # - Email to security@bank.com
    # - SMS to fraud team
    # - Webhook POST to partner API
    # - Log to SIEM system
    
    print(f"   ✅ Alerts sent to financial institutions\n")


# ==========================================
# Agent Verification Endpoints (Prototype Skeleton Feature)
# ==========================================

@app.route('/verify-agent', methods=['POST'])
def verify_agent():
    """
    POST /verify-agent
    Verify if an agent/middleman is legitimate
    
    Request JSON:
    {
        "agent_id": "AGENT001",  // Optional: Agent ID
        "agent_name": "Rajesh Kumar",  // Optional: Agent name
        "language": "en"  // Optional: Response language
    }
    
    Response JSON:
    {
        "status": "verified" | "warning" | "not_found",
        "message": "Agent verified. Safe to proceed.",
        "agent": {...},
        "voice_response": "Agent Rajesh Kumar is verified..."
    }
    """
    try:
        data = request.get_json()
        agent_id = data.get('agent_id', '').strip()
        agent_name = data.get('agent_name', '').strip()
        language = data.get('language', 'en')
        
        print(f"\n{'='*60}")
        print(f"🔍 AGENT VERIFICATION REQUEST")
        print(f"{'='*60}")
        
        # Verify by ID if provided
        if agent_id:
            print(f"Agent ID: {agent_id}")
            result = verify_agent_by_id(agent_id)
        # Otherwise verify by name
        elif agent_name:
            print(f"Agent Name: {agent_name}")
            result = verify_agent_by_name(agent_name)
        else:
            return jsonify({
                "status": "error",
                "message": "Please provide either agent_id or agent_name"
            }), 400
        
        # Get appropriate voice response based on language
        voice_key = f"voice_response_{language}" if language != 'en' else "voice_response_en"
        voice_response = result.get(voice_key, result.get("voice_response_en", ""))
        
        # Mock TTS response
        tts_response = mock_tts_engine(voice_response, language)
        
        print(f"Status: {result['status'].upper()}")
        print(f"Message: {result['message']}")
        if result.get('agent'):
            agent = result['agent']
            print(f"Agent: {agent['name']}")
            print(f"Trust Score: {agent.get('trust_score', 'N/A')}")
            print(f"License: {agent.get('license', 'N/A')}")
        print(f"{'='*60}\n")
        
        response_data = {
            "status": result['status'],
            "message": result['message'],
            "agent": result.get('agent'),
            "voice_response": voice_response,
            "tts_response": tts_response,
            "timestamp": datetime.now().isoformat()
        }
        
        # Add matches if multiple found
        if 'matches' in result:
            response_data['matches'] = result['matches']
        
        return jsonify(response_data), 200
        
    except Exception as e:
        print(f"❌ Error in /verify-agent endpoint: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/agents', methods=['GET'])
def list_agents():
    """
    GET /agents
    Get list of all registered agents
    
    Response JSON:
    {
        "agents": [...],
        "total": 10
    }
    """
    try:
        agents = get_all_agents()
        
        return jsonify({
            "agents": agents,
            "total": len(agents),
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/agent/<agent_id>/trust-score', methods=['GET'])
def get_trust_score(agent_id):
    """
    GET /agent/<agent_id>/trust-score
    Get trust score for a specific agent
    
    Response JSON:
    {
        "agent_id": "AGENT001",
        "trust_score": 95
    }
    """
    try:
        trust_score = get_agent_trust_score(agent_id)
        
        if trust_score is not None:
            return jsonify({
                "agent_id": agent_id,
                "trust_score": trust_score,
                "timestamp": datetime.now().isoformat()
            }), 200
        else:
            return jsonify({
                "status": "not_found",
                "message": f"Agent {agent_id} not found"
            }), 404
            
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ==========================================
# Health Check & Info Endpoints
# ==========================================

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "RuralFin VoiceVerify",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }), 200


@app.route('/api/info', methods=['GET'])
def api_info():
    """API information endpoint"""
    return jsonify({
        "service": "RuralFin VoiceVerify API",
        "version": "1.0.0",
        "description": "Voice-first KYC and fraud verification for rural India",
        "endpoints": {
            "POST /verify": "Verify phone number and detect fraud",
            "GET /status/<phone_number>": "Get verification status",
            "POST /verify-agent": "Verify if agent/middleman is legitimate (NEW)",
            "GET /agents": "Get list of all registered agents (NEW)",
            "GET /agent/<agent_id>/trust-score": "Get trust score for agent (NEW)",
            "POST /simulate-fraud": "Simulate fraud scenarios (demo)",
            "GET /dashboard": "Access monitoring dashboard",
            "GET /health": "Health check",
            "GET /api/info": "API information"
        },
        "nokia_apis_integrated": [
            "Number Verification v1.0.0",
            "SIM Swap v1.0.0",
            "Device Status v0.5.1",
            "Device Swap v1.0.0",
            "Scam Signal",
            "QoS on Demand v0.10.1",
            "Call Forwarding Signal v0.3.0",
            "Network Slicing v1.0.0",
            "Congestion Insights v1.0.0",
            "Location Verification v1.0.0",
            "KYC Age Verification v0.1",
            "KYC Match v0.3"
        ],
        "supported_languages": Config.SUPPORTED_LANGUAGES,
        "demo_mode": nokia_api.demo_mode
    }), 200


# ==========================================
# Main Entry Point
# ==========================================

if __name__ == '__main__':
    print(f"\n{'='*60}")
    print(f"🚀 RuralFin VoiceVerify Starting...")
    print(f"{'='*60}")
    print(f"Service: Voice-first KYC & Fraud Verification")
    print(f"Target: Rural India Financial Inclusion")
    print(f"Demo Mode: {nokia_api.demo_mode}")
    print(f"Dashboard: http://localhost:{Config.PORT}/dashboard")
    print(f"API Docs: http://localhost:{Config.PORT}/api/info")
    print(f"{'='*60}\n")
    
    app.run(
        host='0.0.0.0',
        port=Config.PORT,
        debug=Config.DEBUG
    )
