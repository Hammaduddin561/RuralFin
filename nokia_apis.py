"""
Nokia Network-as-Code API Integration Module
All Nokia API integrations with placeholder functions for hackathon demo

RapidAPI Documentation: https://rapidapi.com/Nokia/api/network-as-code
"""
import requests
from datetime import datetime, timedelta
import random
from config import Config

class NokiaNetworkAPI:
    """
    Nokia Network-as-Code API Integration
    Replace mock functions with real API calls for production
    """
    
    def __init__(self, api_key=None, api_host=None):
        self.api_key = api_key or Config.RAPID_API_KEY
        self.api_host = api_host or Config.RAPID_API_HOST
        self.base_url = f"https://{self.api_host}"
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": self.api_host,
            "Content-Type": "application/json"
        }
        self.demo_mode = (self.api_key == 'DEMO_MODE')
    
    def _make_request(self, method, endpoint, data=None):
        """
        Generic method to make API requests
        Replace this with actual API calls in production
        """
        if self.demo_mode:
            print(f"🔧 DEMO MODE: Would call {method} {endpoint} with data: {data}")
            return None
        
        try:
            url = f"{self.base_url}{endpoint}"
            if method == "POST":
                response = requests.post(url, json=data, headers=self.headers, timeout=10)
            elif method == "GET":
                response = requests.get(url, headers=self.headers, timeout=10)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ API Request Error: {e}")
            return None
    
    # ==========================================
    # 1. Number Verification API v1.0.0
    # ==========================================
    def verify_number(self, phone_number):
        """
        Verify if the phone number is valid and active
        
        Real API Endpoint: POST /number-verification/v1/verify
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number in E.164 format (e.g., +919876543210)
        
        Returns:
            dict: {"verified": bool, "carrier": str, "type": str, "status": str}
        """
        print(f"📞 Number Verification API: Checking {phone_number}")
        
        # TODO: Uncomment for real API integration
        # endpoint = "/number-verification/v1/verify"
        # data = {"phoneNumber": phone_number}
        # result = self._make_request("POST", endpoint, data)
        # return result
        
        # DEMO: Simulate realistic API response based on phone number patterns
        # Nokia test numbers: +34999999091000 to +34999999091005
        # Indian numbers: +91XXXXXXXXXX
        
        # Simulate verification logic
        is_nokia_test = phone_number.startswith('+34999999091')
        is_indian = phone_number.startswith('+91')
        has_valid_length = len(phone_number) >= 12
        
        if is_nokia_test:
            # Nokia test numbers are always valid
            verified = True
            carrier = "Telefónica (Test Network)"
            status = "active"
            number_type = "mobile"
        elif is_indian and has_valid_length:
            # Simulate realistic Indian carriers
            carriers = ["Airtel", "Jio", "Vi (Vodafone Idea)", "BSNL"]
            verified = True
            carrier = random.choice(carriers)
            status = "active"
            number_type = "mobile"
        elif has_valid_length:
            # International number
            verified = True
            carrier = "International Carrier"
            status = "active"
            number_type = "mobile"
        else:
            # Invalid number
            verified = False
            carrier = "Unknown"
            status = "inactive"
            number_type = "invalid"
        
        return {
            "verified": verified,
            "carrier": carrier,
            "type": number_type,
            "status": status,
            "timestamp": datetime.now().isoformat()
        }
    
    # ==========================================
    # 2. SIM Swap API v1.0.0
    # ==========================================
    def check_sim_swap(self, phone_number, max_age_hours=72):
        """
        Check if SIM card was recently swapped (potential fraud indicator)
        
        Real API Endpoint: POST /sim-swap/v1/check
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to check
            max_age_hours (int): Maximum hours to consider recent
        
        Returns:
            dict: {"swapped": bool, "swap_date": str, "hours_ago": int, "risk_level": str}
        """
        print(f"🔄 SIM Swap API: Checking {phone_number} for swaps in last {max_age_hours}h")
        
        # TODO: Uncomment for real API integration
        # endpoint = "/sim-swap/v1/check"
        # data = {
        #     "phoneNumber": phone_number,
        #     "maxAge": max_age_hours
        # }
        # result = self._make_request("POST", endpoint, data)
        # return result
        
        # DEMO: Simulate realistic SIM swap detection
        # Use phone number to create consistent demo behavior
        phone_hash = sum(ord(c) for c in phone_number) % 100
        
        # 15% of numbers show recent SIM swap (fraud indicator)
        swapped = phone_hash < 15
        
        if swapped:
            hours_ago = (phone_hash % 48) + 1  # 1-48 hours ago
            swap_date = (datetime.now() - timedelta(hours=hours_ago)).isoformat()
            risk = "high" if hours_ago < 24 else "medium"
        else:
            hours_ago = None
            swap_date = None
            risk = "low"
        
        return {
            "swapped": swapped,
            "swap_date": swap_date,
            "hours_ago": hours_ago,
            "risk_level": risk,
            "timestamp": datetime.now().isoformat()
        }

    # ==========================================
    # 3. Device Status API v0.5.1
    # ==========================================
    def get_device_status(self, phone_number):
        """
        Get current device connection status
        
        Real API Endpoint: POST /device-status/v0.5/status
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to check
        
        Returns:
            dict: {"connected": bool, "roaming": bool, "country_code": str, "status": str}
        """
        print(f"📱 Device Status API: Getting status for {phone_number}")
        
        # TODO: Uncomment for real API integration
        # endpoint = "/device-status/v0.5/status"
        # data = {"phoneNumber": phone_number}
        # result = self._make_request("POST", endpoint, data)
        # return result
        
        # DEMO: Simulate realistic device status
        phone_hash = sum(ord(c) for c in phone_number) % 100
        
        # 95% devices are connected, 5% offline
        connected = phone_hash < 95
        # 10% are roaming
        roaming = phone_hash % 10 == 0
        
        # Determine network type
        if phone_hash < 60:
            network_type = "4G"
        elif phone_hash < 90:
            network_type = "5G"
        else:
            network_type = "3G"
        
        # Determine country based on phone prefix
        if phone_number.startswith('+91'):
            country_code = "IN"
        elif phone_number.startswith('+34'):
            country_code = "ES"
        else:
            country_code = "XX"
        
        status = "online" if connected else "offline"
        
        return {
            "connected": connected,
            "roaming": roaming,
            "country_code": country_code,
            "network_type": network_type,
            "status": status,
            "timestamp": datetime.now().isoformat()
        }

    
    # ==========================================
    # 4. Device Swap API v1.0.0
    # ==========================================
    def check_device_swap(self, phone_number, device_id):
        """
        Check if device has changed for this phone number (fraud indicator)
        
        Real API Endpoint: POST /device-swap/v1/check
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to check
            device_id (str): Device identifier (IMEI or device fingerprint)
        
        Returns:
            dict: {"device_match": bool, "last_device_id": str, "swap_detected": bool}
        """
        print(f"🔀 Device Swap API: Checking device {device_id} for {phone_number}")
        
        # TODO: Uncomment for real API integration
        # endpoint = "/device-swap/v1/check"
        # data = {
        #     "phoneNumber": phone_number,
        #     "deviceId": device_id
        # }
        # result = self._make_request("POST", endpoint, data)
        # return result
        
        # DEMO: Simulate realistic device swap detection
        # Use combination of phone and device to create consistent behavior
        combined_hash = sum(ord(c) for c in phone_number + device_id) % 100
        
        # 8% of checks show device swap (fraud indicator)
        swap_detected = combined_hash < 8
        
        if swap_detected:
            # Generate a different device ID to show swap
            last_device_id = f"DEVICE_{random.randint(10000, 99999)}"
            device_match = False
            risk = "high"
        else:
            last_device_id = device_id
            device_match = True
            risk = "low"
        
        return {
            "device_match": device_match,
            "current_device": device_id,
            "last_device_id": last_device_id,
            "swap_detected": swap_detected,
            "risk_level": risk,
            "timestamp": datetime.now().isoformat()
        }
    
    # ==========================================
    # 5. Scam Signal API (Optional)
    # ==========================================
    def check_scam_signal(self, phone_number):
        """
        Check if phone number has scam indicators from network data
        
        Real API Endpoint: POST /scam-signal/v1/check
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to check
        
        Returns:
            dict: {"is_scam": bool, "confidence": float, "indicators": list}
        """
        print(f"⚠️ Scam Signal API: Checking {phone_number}")
        
        # TODO: Uncomment for real API integration
        # endpoint = "/scam-signal/v1/check"
        # data = {"phoneNumber": phone_number}
        # result = self._make_request("POST", endpoint, data)
        # return result
        
        # DEMO: Simulate realistic scam detection
        phone_hash = sum(ord(c) for c in phone_number) % 100
        
        # 5% of numbers are flagged as potential scam
        is_scam = phone_hash < 5
        
        if is_scam:
            confidence = 0.70 + (phone_hash % 25) / 100  # 0.70 to 0.95
            indicators = [
                "multiple_failed_verifications",
                "suspicious_call_pattern",
                "reported_by_users"
            ]
            risk = "high"
        else:
            confidence = 0.05 + (phone_hash % 20) / 100  # 0.05 to 0.25
            indicators = []
            risk = "low"
        
        return {
            "is_scam": is_scam,
            "scam_detected": is_scam,  # Alternative key for compatibility
            "confidence": confidence,
            "indicators": indicators,
            "risk_level": risk,
            "timestamp": datetime.now().isoformat()
        }

    
    # ==========================================
    # 6. QoS on Demand API v0.10.1
    # ==========================================
    async def create_qod_session(self, phone_number, duration_seconds=300, qos_profile="VOICE_CALL"):
        """
        Create Quality of Service session for better voice call quality
        
        Real API Endpoint: POST /qos-on-demand/v0.10/sessions
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number for QoS
            duration_seconds (int): Session duration
            qos_profile (str): QoS profile type (VOICE_CALL, VIDEO_CALL, etc.)
        
        Returns:
            dict: {"session_id": str, "status": str, "expires_at": str}
        """
        print(f"📡 QoS on Demand API: Creating session for {phone_number}")
        
        # TODO: Replace with real API call
        # endpoint = "/qos-on-demand/v0.10/sessions"
        # data = {
        #     "phoneNumber": phone_number,
        #     "duration": duration_seconds,
        #     "qosProfile": qos_profile
        # }
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response
        session_id = f"QOS_{random.randint(10000, 99999)}"
        expires_at = (datetime.now() + timedelta(seconds=duration_seconds)).isoformat()
        
        return {
            "session_id": session_id,
            "status": "active",
            "qos_profile": qos_profile,
            "expires_at": expires_at,
            "bandwidth_guaranteed": "100 kbps"
        }
    
    # ==========================================
    # 7. Call Forwarding Signal API v0.3.0
    # ==========================================
    def check_call_forwarding(self, phone_number):
        """
        Check if call forwarding is active (potential fraud indicator)
        
        Real API Endpoint: POST /call-forwarding-signal/v0.3/check
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to check
        
        Returns:
            dict: {"forwarding_active": bool, "forwarded_to": str}
        """
        print(f"📞➡️ Call Forwarding Signal API: Checking {phone_number}")
        
        # TODO: Replace with real API call
        # endpoint = "/call-forwarding-signal/v0.3/check"
        # data = {"phoneNumber": phone_number}
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response - simulate 2% chance of call forwarding
        forwarding_active = random.random() < 0.02
        
        return {
            "forwarding_active": forwarding_active,
            "forwarded_to": "+919999999999" if forwarding_active else None,
            "risk_level": "medium" if forwarding_active else "low"
        }
    
    # ==========================================
    # 8. Network Slicing / Slice Device Attach v1.0.0
    # ==========================================
    def attach_to_network_slice(self, phone_number, slice_id="financial_services"):
        """
        Attach device to dedicated network slice for secure transactions
        
        Real API Endpoint: POST /network-slicing/v1/attach
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to attach
            slice_id (str): Network slice identifier
        
        Returns:
            dict: {"attached": bool, "slice_id": str, "priority_level": int}
        """
        print(f"🌐 Network Slicing API: Attaching {phone_number} to slice {slice_id}")
        
        # TODO: Replace with real API call
        # endpoint = "/network-slicing/v1/attach"
        # data = {
        #     "phoneNumber": phone_number,
        #     "sliceId": slice_id
        # }
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response
        return {
            "attached": True,
            "slice_id": slice_id,
            "priority_level": 1,
            "latency_ms": 10,
            "status": "active"
        }
    
    # ==========================================
    # 9. Congestion Insights API v1.0.0
    # ==========================================
    def get_congestion_insights(self, phone_number):
        """
        Get network congestion information for optimal call timing
        
        Real API Endpoint: POST /congestion-insights/v1/check
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number location to check
        
        Returns:
            dict: {"congestion_level": str, "recommended_time": str}
        """
        print(f"📊 Congestion Insights API: Checking network for {phone_number}")
        
        # TODO: Replace with real API call
        # endpoint = "/congestion-insights/v1/check"
        # data = {"phoneNumber": phone_number}
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response
        congestion_levels = ["low", "medium", "high"]
        level = random.choice(congestion_levels)
        
        return {
            "congestion_level": level,
            "recommended_time": "now" if level == "low" else "in 30 minutes",
            "quality_score": 90 if level == "low" else 60
        }
    
    # ==========================================
    # 10. Location Verification API v1.0.0 (Optional)
    # ==========================================
    def verify_location(self, phone_number, expected_lat, expected_lon, radius_meters=5000):
        """
        Verify device is within expected geographic area
        
        Real API Endpoint: POST /location-verification/v1/verify
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to verify
            expected_lat (float): Expected latitude
            expected_lon (float): Expected longitude
            radius_meters (int): Acceptable radius in meters
        
        Returns:
            dict: {"verified": bool, "distance_meters": int}
        """
        print(f"📍 Location Verification API: Verifying {phone_number} location")
        
        # TODO: Replace with real API call
        # endpoint = "/location-verification/v1/verify"
        # data = {
        #     "phoneNumber": phone_number,
        #     "latitude": expected_lat,
        #     "longitude": expected_lon,
        #     "radius": radius_meters
        # }
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response
        distance = random.randint(0, 10000)
        verified = distance <= radius_meters
        
        return {
            "verified": verified,
            "distance_meters": distance,
            "within_radius": verified
        }
    
    # ==========================================
    # 11. KYC Age Verification API v0.1 (Optional)
    # ==========================================
    def verify_age(self, phone_number, minimum_age=18):
        """
        Verify user meets minimum age requirement
        
        Real API Endpoint: POST /kyc-age-verification/v0.1/verify
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to verify
            minimum_age (int): Minimum required age
        
        Returns:
            dict: {"age_verified": bool, "meets_requirement": bool}
        """
        print(f"🎂 KYC Age Verification API: Verifying age for {phone_number}")
        
        # TODO: Replace with real API call
        # endpoint = "/kyc-age-verification/v0.1/verify"
        # data = {
        #     "phoneNumber": phone_number,
        #     "minimumAge": minimum_age
        # }
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response - simulate 95% meeting age requirement
        meets_requirement = random.random() < 0.95
        
        return {
            "age_verified": True,
            "meets_requirement": meets_requirement,
            "minimum_age": minimum_age
        }
    
    # ==========================================
    # 12. KYC Match API v0.3 (Optional)
    # ==========================================
    def verify_kyc_match(self, phone_number, name, id_number):
        """
        Verify if provided details match carrier records
        
        Real API Endpoint: POST /kyc-match/v0.3/verify
        Documentation: https://rapidapi.com/Nokia/api/network-as-code
        
        Args:
            phone_number (str): Phone number to verify
            name (str): User's name
            id_number (str): Government ID number
        
        Returns:
            dict: {"match": bool, "confidence": float}
        """
        print(f"🆔 KYC Match API: Verifying KYC details for {phone_number}")
        
        # TODO: Replace with real API call
        # endpoint = "/kyc-match/v0.3/verify"
        # data = {
        #     "phoneNumber": phone_number,
        #     "name": name,
        #     "idNumber": id_number
        # }
        # result = self._make_request("POST", endpoint, data)
        
        # Mock response - simulate 90% match rate
        match = random.random() < 0.90
        
        return {
            "match": match,
            "confidence": random.uniform(0.85, 0.99) if match else random.uniform(0.1, 0.5),
            "status": "verified" if match else "mismatch"
        }


# Singleton instance
nokia_api = NokiaNetworkAPI()
