@echo off
echo.
echo ============================================================
echo  RURALPIN VOICEVERIFY - QUICK VERIFICATION
echo ============================================================
echo.
echo Testing core components...
echo.

python -c "from app import mock_stt_engine, mock_tts_engine, detect_fraud; from nokia_apis import NokiaNetworkAPI; from agent_database import verify_agent_by_id; print('✅ All imports successful'); api = NokiaNetworkAPI(); phone = '+34999999091000'; print(f'✅ Nokia API test: {api.verify_number(phone)[\"verified\"]}'); agent = verify_agent_by_id('AGENT001'); print(f'✅ Agent test: {agent[\"name\"]} (Trust: {agent[\"trust_score\"]}/100)'); print('\n🎉 PROJECT IS WORKING! Ready to start server.')"

echo.
echo ============================================================
echo  TO START THE SERVER AND DASHBOARD:
echo ============================================================
echo    python app.py
echo.
echo  Then open: http://localhost:5000/dashboard
echo.
echo  Test with Nokia numbers: +34999999091000 to +34999999091005
echo ============================================================
echo.
pause
