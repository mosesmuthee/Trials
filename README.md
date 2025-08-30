# HaliCred USSD Service

Implementation of USSD service using Africa's Talking API for HaliCred financial services.

## Features

- **Main Menu Navigation**: Credit score checking, loan applications, account balance, transaction history
- **Session Management**: Handles USSD sessions with proper state management
- **Backend Integration**: Connects to HaliCred backend API for data
- **SMS Integration**: Sends detailed reports via SMS
- **Error Handling**: Comprehensive error handling and logging

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your Africa's Talking API credentials
   ```

3. **Run Service**
   ```bash
   python run.py
   ```

4. **Test Service**
   ```bash
   python test_ussd.py
   ```

## Configuration

Set these environment variables in your `.env` file:

- `AT_USERNAME`: Africa's Talking username (default: sandbox)
- `AT_API_KEY`: Your Africa's Talking API key (required)
- `BACKEND_URL`: HaliCred backend API URL
- `USSD_HOST`: Service host (default: 0.0.0.0)
- `USSD_PORT`: Service port (default: 5000)

## USSD Menu Structure

```
Main Menu
├── 1. Check Credit Score
├── 2. Loan Application
│   ├── 1. Quick Loan (Up to 10,000 KES)
│   ├── 2. Personal Loan
│   ├── 3. Business Loan
│   └── 4. Check Loan Status
├── 3. Account Balance
├── 4. Transaction History
│   ├── 1. Last 5 transactions
│   ├── 2. This week
│   ├── 3. This month
│   └── 4. Custom period
├── 5. Profile Settings
│   ├── 1. Update PIN
│   ├── 2. Update Personal Info
│   ├── 3. Notification Settings
│   └── 4. Account Security
├── 6. Help & Support
└── 0. Exit
```

## API Endpoints

- `POST /ussd` - Main USSD callback endpoint
- `GET /health` - Health check endpoint

## Files

- `ussd_service.py` - Main USSD service implementation
- `config.py` - Configuration management
- `run.py` - Service runner script
- `test_ussd.py` - Test script
- `requirements.txt` - Python dependencies
- `.env.example` - Environment variables template
