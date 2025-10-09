"""
Configuration file for RuralFin VoiceVerify
"""
import os

# Try to load dotenv, but don't fail if not available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class Config:
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
    PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # Nokia Network-as-Code API Configuration
    RAPID_API_KEY = os.getenv('RAPID_API_KEY', 'DEMO_MODE')
    RAPID_API_HOST = os.getenv('RAPID_API_HOST', 'network-as-code.p.rapidapi.com')
    
    # API Base URLs
    NOKIA_API_BASE = f"https://{RAPID_API_HOST}"
    
    # Fraud Detection Thresholds
    MAX_FAILED_ATTEMPTS = 3
    SIM_SWAP_RISK_HOURS = 72  # Hours since SIM swap to consider high risk
    
    # Dashboard Polling Interval (milliseconds)
    DASHBOARD_POLL_INTERVAL = 2000
    
    # Supported Languages for TTS/STT
    SUPPORTED_LANGUAGES = ['en', 'hi', 'te', 'ta', 'bn', 'mr', 'gu', 'kn', 'ml', 'pa']
