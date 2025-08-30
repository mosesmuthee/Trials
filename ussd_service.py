"""
USSD Service for HaliCred using Africa's Talking API
Handles USSD sessions, menu navigation, and user interactions
"""

import os
import logging
from typing import Dict, Optional
from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv
import africastalking
import json
import requests
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app instance
app = FastAPI(title="HaliCred USSD Service", version="1.0.0")

class USSDService:
    def __init__(self):
        self.setup_africastalking()
        self.sessions = {}  # In-memory session storage
        
    def setup_africastalking(self):
        """Initialize Africa's Talking SDK"""
        username = os.getenv('AT_USERNAME', 'sandbox')
        api_key = os.getenv('AT_API_KEY', '')
        
        if not api_key:
            logger.error("Africa's Talking API key not found. Please set AT_API_KEY in .env file")
            raise ValueError("Missing AT_API_KEY")
            
        africastalking.initialize(username, api_key)
        self.sms = africastalking.SMS

# Initialize USSD service instance
ussd_service = USSDService()

@app.post("/ussd")
async def ussd_callback(
    sessionId: str = Form(...),
    serviceCode: str = Form(...),
    phoneNumber: str = Form(...),
    text: str = Form(...)
) -> PlainTextResponse:
    """Main USSD request handler"""
    try:
        logger.info(f"USSD Request - Session: {sessionId}, Phone: {phoneNumber}, Text: '{text}'")
        
        # Handle the USSD flow
        response_text = ussd_service.process_ussd_input(sessionId, phoneNumber, text)
        
        return PlainTextResponse(content=response_text)
        
    except Exception as e:
        logger.error(f"Error handling USSD request: {str(e)}")
        return PlainTextResponse(
            content="CON Service temporarily unavailable. Please try again later."
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "HaliCred USSD"}

    def process_ussd_input(self, session_id: str, phone_number: str, text: str) -> str:
        """Process USSD input and return appropriate response"""
        
        # Initialize session if not exists
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                'phone': phone_number,
                'level': 0,
                'data': {},
                'created_at': datetime.now()
            }
        
        session = self.sessions[session_id]
        text_array = text.split('*') if text else ['']
        level = len(text_array) - 1
        
        # Main menu logic
        if level == 0:
            return self.show_main_menu()
        elif level == 1:
            return self.handle_main_menu_selection(text_array[0], session)
        else:
            return self.handle_submenu_navigation(text_array, session, level)
    
    def show_main_menu(self) -> str:
        """Display the main USSD menu"""
        menu = "CON Welcome to HaliCred\n"
        menu += "1. Check Credit Score\n"
        menu += "2. Loan Application\n"
        menu += "3. Account Balance\n"
        menu += "4. Transaction History\n"
        menu += "5. Profile Settings\n"
        menu += "6. Help & Support\n"
        menu += "0. Exit"
        return menu
    
    def handle_main_menu_selection(self, choice: str, session: Dict) -> str:
        """Handle main menu selections"""
        session['main_choice'] = choice
        
        if choice == '1':
            return self.credit_score_menu(session)
        elif choice == '2':
            return self.loan_application_menu(session)
        elif choice == '3':
            return self.account_balance_menu(session)
        elif choice == '4':
            return self.transaction_history_menu(session)
        elif choice == '5':
            return self.profile_settings_menu(session)
        elif choice == '6':
            return self.help_support_menu(session)
        elif choice == '0':
            return "END Thank you for using HaliCred. Goodbye!"
        else:
            return "CON Invalid selection. Please try again.\n" + self.show_main_menu()
    
    def credit_score_menu(self, session: Dict) -> str:
        """Credit score checking submenu"""
        phone = session['phone']
        # This would typically call your backend API
        try:
            score_data = self.get_credit_score(phone)
            if score_data:
                response = f"END Your Credit Score: {score_data['score']}/850\n"
                response += f"Status: {score_data['status']}\n"
                response += f"Last Updated: {score_data['last_updated']}\n"
                response += "SMS with detailed report sent to your phone."
                
                # Send detailed SMS
                self.send_credit_score_sms(phone, score_data)
                return response
            else:
                return "END Credit score not available. Please register first or contact support."
        except Exception as e:
            logger.error(f"Error fetching credit score: {str(e)}")
            return "END Unable to fetch credit score. Please try again later."
    
    def loan_application_menu(self, session: Dict) -> str:
        """Loan application submenu"""
        menu = "CON Loan Application\n"
        menu += "1. Quick Loan (Up to 10,000 KES)\n"
        menu += "2. Personal Loan\n"
        menu += "3. Business Loan\n"
        menu += "4. Check Loan Status\n"
        menu += "0. Back to Main Menu"
        return menu
    
    def account_balance_menu(self, session: Dict) -> str:
        """Account balance checking"""
        phone = session['phone']
        try:
            balance_data = self.get_account_balance(phone)
            if balance_data:
                response = f"END Account Balance\n"
                response += f"Available: KES {balance_data['available']}\n"
                response += f"Pending: KES {balance_data['pending']}\n"
                response += f"Credit Limit: KES {balance_data['credit_limit']}"
                return response
            else:
                return "END Account not found. Please register first."
        except Exception as e:
            logger.error(f"Error fetching balance: {str(e)}")
            return "END Unable to fetch balance. Please try again later."
    
    def transaction_history_menu(self, session: Dict) -> str:
        """Transaction history submenu"""
        menu = "CON Transaction History\n"
        menu += "1. Last 5 transactions\n"
        menu += "2. This week\n"
        menu += "3. This month\n"
        menu += "4. Custom period\n"
        menu += "0. Back to Main Menu"
        return menu
    
    def profile_settings_menu(self, session: Dict) -> str:
        """Profile settings submenu"""
        menu = "CON Profile Settings\n"
        menu += "1. Update PIN\n"
        menu += "2. Update Personal Info\n"
        menu += "3. Notification Settings\n"
        menu += "4. Account Security\n"
        menu += "0. Back to Main Menu"
        return menu
    
    def help_support_menu(self, session: Dict) -> str:
        """Help and support submenu"""
        response = "END HaliCred Support\n"
        response += "Call: +254-XXX-XXXXXX\n"
        response += "Email: support@halicred.com\n"
        response += "WhatsApp: +254-XXX-XXXXXX\n"
        response += "Office Hours: Mon-Fri 8AM-6PM"
        return response
    
    def handle_submenu_navigation(self, text_array: list, session: Dict, level: int) -> str:
        """Handle navigation within submenus"""
        main_choice = session.get('main_choice', '')
        current_choice = text_array[level]
        
        if main_choice == '2':  # Loan application
            return self.handle_loan_application_flow(text_array, session, level)
        elif main_choice == '4':  # Transaction history
            return self.handle_transaction_history_flow(text_array, session, level)
        elif main_choice == '5':  # Profile settings
            return self.handle_profile_settings_flow(text_array, session, level)
        else:
            return "END Invalid navigation. Please start again."
    
    def handle_loan_application_flow(self, text_array: list, session: Dict, level: int) -> str:
        """Handle loan application flow"""
        if level == 2:
            loan_type = text_array[1]
            if loan_type == '1':  # Quick loan
                return "CON Enter amount (100-10000):"
            elif loan_type == '4':  # Check status
                return self.check_loan_status(session['phone'])
            else:
                return "CON Feature coming soon. Press 0 to go back."
        elif level == 3:
            # Process loan amount
            amount = text_array[2]
            try:
                loan_amount = float(amount)
                if 100 <= loan_amount <= 10000:
                    # Process quick loan application
                    result = self.process_quick_loan(session['phone'], loan_amount)
                    return f"END {result}"
                else:
                    return "END Invalid amount. Quick loans are between 100-10,000 KES."
            except ValueError:
                return "END Invalid amount entered. Please try again."
        
        return "END Invalid selection."
    
    def handle_transaction_history_flow(self, text_array: list, session: Dict, level: int) -> str:
        """Handle transaction history flow"""
        if level == 2:
            history_type = text_array[1]
            phone = session['phone']
            
            try:
                transactions = self.get_transaction_history(phone, history_type)
                if transactions:
                    response = "END Recent Transactions:\n"
                    for i, txn in enumerate(transactions[:5], 1):
                        response += f"{i}. {txn['date']} - KES {txn['amount']} ({txn['type']})\n"
                    response += "\nFull statement sent via SMS."
                    
                    # Send detailed SMS
                    self.send_transaction_sms(phone, transactions)
                    return response
                else:
                    return "END No transactions found."
            except Exception as e:
                logger.error(f"Error fetching transactions: {str(e)}")
                return "END Unable to fetch transactions. Please try again later."
        
        return "END Invalid selection."
    
    def handle_profile_settings_flow(self, text_array: list, session: Dict, level: int) -> str:
        """Handle profile settings flow"""
        if level == 2:
            setting_type = text_array[1]
            if setting_type == '1':  # Update PIN
                return "CON Enter new 4-digit PIN:"
            else:
                return "CON Feature coming soon. Contact support for assistance."
        elif level == 3 and session.get('main_choice') == '5' and text_array[1] == '1':
            # Process PIN update
            new_pin = text_array[2]
            if len(new_pin) == 4 and new_pin.isdigit():
                # In real implementation, you'd hash and store the PIN securely
                return "END PIN updated successfully. Please remember your new PIN."
            else:
                return "END Invalid PIN. Must be 4 digits."
        
        return "END Invalid selection."
    
    # Backend API integration methods
    def get_credit_score(self, phone: str) -> Optional[Dict]:
        """Fetch credit score from backend API"""
        try:
            # Replace with actual backend API endpoint
            backend_url = os.getenv('BACKEND_URL', 'http://localhost:8000')
            response = requests.get(f"{backend_url}/api/credit-score/{phone}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            logger.error(f"Error fetching credit score: {str(e)}")
            return None
    
    def get_account_balance(self, phone: str) -> Optional[Dict]:
        """Fetch account balance from backend API"""
        try:
            backend_url = os.getenv('BACKEND_URL', 'http://localhost:8000')
            response = requests.get(f"{backend_url}/api/balance/{phone}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            logger.error(f"Error fetching balance: {str(e)}")
            return None
    
    def get_transaction_history(self, phone: str, period: str) -> Optional[list]:
        """Fetch transaction history from backend API"""
        try:
            backend_url = os.getenv('BACKEND_URL', 'http://localhost:8000')
            response = requests.get(f"{backend_url}/api/transactions/{phone}?period={period}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            logger.error(f"Error fetching transactions: {str(e)}")
            return None
    
    def process_quick_loan(self, phone: str, amount: float) -> str:
        """Process quick loan application"""
        try:
            backend_url = os.getenv('BACKEND_URL', 'http://localhost:8000')
            data = {'phone': phone, 'amount': amount, 'type': 'quick_loan'}
            response = requests.post(f"{backend_url}/api/loans/apply", json=data)
            
            if response.status_code == 200:
                loan_data = response.json()
                return f"Loan application successful! Reference: {loan_data['reference']}. Funds will be disbursed within 24 hours."
            else:
                return "Loan application failed. Please check your eligibility or contact support."
        except Exception as e:
            logger.error(f"Error processing loan: {str(e)}")
            return "Unable to process loan application. Please try again later."
    
    def check_loan_status(self, phone: str) -> str:
        """Check loan application status"""
        try:
            backend_url = os.getenv('BACKEND_URL', 'http://localhost:8000')
            response = requests.get(f"{backend_url}/api/loans/status/{phone}")
            
            if response.status_code == 200:
                loan_data = response.json()
                return f"END Loan Status: {loan_data['status']}\nAmount: KES {loan_data['amount']}\nReference: {loan_data['reference']}"
            else:
                return "END No active loan applications found."
        except Exception as e:
            logger.error(f"Error checking loan status: {str(e)}")
            return "END Unable to check loan status. Please try again later."
    
    def send_credit_score_sms(self, phone: str, score_data: Dict):
        """Send detailed credit score via SMS"""
        try:
            message = f"HaliCred Credit Report:\n"
            message += f"Score: {score_data['score']}/850\n"
            message += f"Status: {score_data['status']}\n"
            message += f"Factors: {score_data.get('factors', 'N/A')}\n"
            message += f"Recommendations: {score_data.get('recommendations', 'Keep up good payment habits')}"
            
            self.sms.send(message, [phone])
        except Exception as e:
            logger.error(f"Error sending SMS: {str(e)}")
    
    def send_transaction_sms(self, phone: str, transactions: list):
        """Send transaction details via SMS"""
        try:
            message = "HaliCred Transaction Statement:\n"
            for txn in transactions[:10]:  # Limit to 10 transactions
                message += f"{txn['date']}: KES {txn['amount']} ({txn['type']})\n"
            
            self.sms.send(message, [phone])
        except Exception as e:
            logger.error(f"Error sending transaction SMS: {str(e)}")
    
if __name__ == '__main__':
    import uvicorn
    # Run the FastAPI USSD service
    logger.info("Starting HaliCred USSD Service with FastAPI")
    uvicorn.run(app, host="0.0.0.0", port=5000, reload=True)
