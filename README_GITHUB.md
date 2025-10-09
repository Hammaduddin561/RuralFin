# 🔐 RuralFin VoiceVerify

**Voice-first KYC and Fraud Verification System for Rural India**

A hackathon project leveraging Nokia Network-as-Code APIs to provide voice-based identity verification and fraud detection for rural India's financial inclusion.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 Problem Statement

Rural India faces significant barriers to financial services:
- **Language barriers** - 80% of rural population not fluent in English
- **Low digital literacy** - Difficulty with forms and text-based systems
- **High fraud rates** - Middleman fraud, SIM swap attacks, identity theft
- **Limited access** - Poor internet connectivity, smartphone penetration

## 💡 Solution

**RuralFin VoiceVerify** enables rural citizens to verify their identity and detect fraud through simple **voice calls** or **WhatsApp voice messages** in their local language.

### Key Features

✅ **Voice-First Interface** - No forms, no typing, just speak  
✅ **Multilingual Support** - Hindi, Telugu, Tamil, Bengali, Marathi, and more  
✅ **12 Nokia APIs** - Comprehensive fraud detection  
✅ **Real-time Verification** - Instant KYC and fraud checks  
✅ **Agent Verification** - Validate middleman legitimacy  
✅ **Low-Tech Compatible** - Works on basic phones via voice calls  

## 🏗️ Architecture

```
Rural User (Voice Call/WhatsApp)
    ↓
Voice Input → STT Engine → Phone Number Extraction
    ↓
Nokia Network-as-Code APIs (12 checks)
    ↓
Fraud Detection Engine (7 indicators)
    ↓
TTS Engine → Voice Response
    ↓
User Receives Verification Result
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Flask 3.0.0
- Nokia Network-as-Code API access (via RapidAPI)

### Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/RuralFin.git
cd RuralFin

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Nokia API key (optional for demo mode)

# Run the application
python app.py
```

### Access Points
- **Dashboard**: http://localhost:5000/dashboard
- **API Endpoint**: http://localhost:5000/verify (POST)
- **Health Check**: http://localhost:5000/health

## 📱 Nokia Network-as-Code APIs

### Integrated APIs (12 Total)

1. **Number Verification** - Validate phone number is active
2. **SIM Swap Detection** - Check for recent SIM changes (fraud indicator)
3. **Device Status** - Verify device connectivity and network
4. **Device Swap Detection** - Detect device changes (fraud indicator)
5. **Scam Signal** - Network-level scam number detection
6. **Call Forwarding Signal** - Detect suspicious call forwarding
7. **QoS on Demand** - Prioritize voice call quality
8. **Network Slicing** - Dedicated network resources
9. **Congestion Insights** - Network performance data
10. **Location Verification** - Verify user location
11. **KYC Age Verification** - Validate age from network data
12. **KYC Match** - Match user details with network records

## 🔍 Fraud Detection

### 7 Fraud Indicators

1. **Invalid Number** - Phone number not verified
2. **Recent SIM Swap** - SIM changed within 72 hours
3. **Device Mismatch** - Different device than last time
4. **Multiple Failed Attempts** - Repeated verification failures
5. **Call Forwarding Active** - Suspicious call routing
6. **Scam Number Flagged** - Network scam database match
7. **Device Offline** - Device not connected to network

### Risk Levels
- **LOW** (0-30 points): Safe to approve
- **MEDIUM** (31-60 points): Review required
- **HIGH** (61-80 points): Additional verification needed
- **CRITICAL** (81-100 points): Reject transaction

## 🧪 Testing

### Run Unit Tests
```bash
python test_units.py
```

### Run Complete Flow Test
```bash
python test_complete_flow.py
```

### Test with Nokia Numbers
```bash
# Nokia provides test numbers: +34999999091000 to +34999999091005
python test_nokia_numbers.py
```

### Manual Dashboard Testing
1. Start server: `python app.py`
2. Open: http://localhost:5000/dashboard
3. Test scenarios:
   - **Clean verification**: +34999999091000
   - **SIM swap**: Click "SIM Swap" then verify
   - **Device swap**: Click "Device Swap" then verify
   - **Agent verification**: Enter AGENT001 (valid) or AGENT007 (flagged)

## 📊 Project Structure

```
RuralFin/
├── app.py                          # Main Flask application
├── nokia_apis.py                   # Nokia API integration (12 APIs)
├── agent_database.py               # Agent verification database
├── config.py                       # Configuration management
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (not in git)
├── .env.example                   # Environment template
├── templates/
│   ├── index.html                 # Home page
│   └── dashboard.html             # Monitoring dashboard
├── static/                        # Static assets (if needed)
├── tests/
│   ├── test_units.py              # Unit tests
│   ├── test_complete_flow.py      # Integration tests
│   ├── test_nokia_numbers.py      # Nokia API tests
│   └── test_agent_verification.py # Agent tests
└── docs/
    ├── README.md                  # This file
    ├── SUMMARY.md                 # Project summary
    ├── HACKATHON_READY.md         # Demo guide
    ├── DASHBOARD_FIXES.md         # API documentation
    └── NOKIA_TEST_NUMBERS.md      # Testing guide
```

## 🎨 Tech Stack

- **Backend**: Python 3.8+, Flask 3.0.0
- **APIs**: Nokia Network-as-Code (RapidAPI)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Storage**: In-memory (demo), extensible to PostgreSQL/MongoDB
- **Voice**: Mock STT/TTS with placeholders for Google/Azure

## 🔐 Security & Privacy

- **No data persistence** in demo mode
- **End-to-end encryption** ready (TLS/SSL)
- **GDPR compliant** architecture
- **Minimal PII storage** - only phone numbers
- **Configurable data retention** policies

## 🌐 Deployment

### Production Checklist

- [ ] Get real Nokia API key from RapidAPI
- [ ] Update `.env` with production credentials
- [ ] Uncomment real API calls in `nokia_apis.py`
- [ ] Implement real STT/TTS services
- [ ] Set up production database (PostgreSQL)
- [ ] Configure SSL/TLS certificates
- [ ] Set up monitoring and logging
- [ ] Deploy to cloud (Heroku, AWS, Azure)

### Environment Variables

```env
# Nokia API (RapidAPI)
RAPID_API_KEY=your_nokia_api_key
RAPID_API_HOST=network-as-code.p.rapidapi.com

# Flask
FLASK_DEBUG=False
FLASK_PORT=5000

# Optional: Database
DATABASE_URL=postgresql://...
```

## 📈 Roadmap

### Phase 1 (Current - Hackathon Demo)
- ✅ Core voice-first verification flow
- ✅ 12 Nokia API integrations
- ✅ Fraud detection engine
- ✅ Agent verification feature
- ✅ Dashboard for monitoring

### Phase 2 (Post-Hackathon)
- [ ] Real STT/TTS integration (Google Cloud/Azure)
- [ ] WhatsApp Business API integration
- [ ] IVR system for phone calls
- [ ] Database persistence (PostgreSQL)
- [ ] Multi-tenant architecture
- [ ] Admin panel for financial institutions

### Phase 3 (Production)
- [ ] ML-based fraud pattern detection
- [ ] Blockchain for audit trail
- [ ] Regional language expansion (15+ languages)
- [ ] Offline verification mode
- [ ] Mobile app for agents
- [ ] Integration with banking APIs

## 🏆 Hackathon Highlights

- **Innovation**: First voice-first KYC for rural India
- **Impact**: 800M+ potential users in rural India
- **Technology**: 12 Nokia Network APIs integrated
- **Completeness**: End-to-end working demo
- **Scalability**: Cloud-ready architecture
- **Security**: Multi-layer fraud detection

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 👥 Team

**Project**: RuralFin VoiceVerify  
**Hackathon**: Nokia Network-as-Code Challenge 2025  
**Category**: Financial Inclusion & Fraud Prevention

## 🙏 Acknowledgments

- **Nokia** - For Network-as-Code APIs
- **RapidAPI** - For API platform
- **Flask Community** - For excellent framework
- **Open Source Contributors** - For libraries used

## 📞 Contact & Support

- **GitHub Issues**: [Report bugs or request features](https://github.com/YOUR_USERNAME/RuralFin/issues)
- **Documentation**: See `/docs` folder
- **Demo Video**: [Coming soon]

---

**Built with ❤️ for Rural India's Financial Inclusion**

*Empowering 800 million rural Indians with voice-first financial verification*
