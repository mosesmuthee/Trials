"""
Configuration settings for HaliCred USSD Service
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration class"""
    
    # Africa's Talking Configuration
    AT_USERNAME = os.getenv('AT_USERNAME', 'sandbox')
    AT_API_KEY = os.getenv('AT_API_KEY', '')
    
    # Backend API Configuration
    BACKEND_URL = os.getenv('BACKEND_URL', 'http://localhost:8000')
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'halicred-ussd-secret-key')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # USSD Service Configuration
    HOST = os.getenv('USSD_HOST', '0.0.0.0')
    PORT = int(os.getenv('USSD_PORT', 5000))
    
    # Session Configuration
    SESSION_TIMEOUT = 300  # 5 minutes
    MAX_SESSIONS = 1000
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def validate_config(cls):
        """Validate required configuration"""
        required_vars = ['AT_API_KEY']
        missing_vars = []
        
        for var in required_vars:
            if not getattr(cls, var):
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
        
        return True

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    
class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOG_LEVEL = 'WARNING'

# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
