"""
Trading System Configuration
Centralizes all configuration parameters and environment variables.
"""
import os
import logging
from typing import Dict, Any
from dataclasses import dataclass
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@dataclass
class TradingConfig:
    """Trading system configuration parameters"""
    
    # API Keys (Store securely in Firebase in production)
    EXCHANGE_API_KEY: str = os.getenv("EXCHANGE_API_KEY", "")
    EXCHANGE_SECRET: str = os.getenv("EXCHANGE_SECRET", "")
    
    # Firebase Configuration
    FIREBASE_CREDENTIALS_PATH: str = os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase_credentials.json")
    FIREBASE_DB_URL: str = os.getenv("FIREBASE_DB_URL", "")
    
    # Trading Parameters
    INITIAL_CAPITAL: float = float(os.getenv("INITIAL_CAPITAL", "10000.0"))
    MAX_POSITION_SIZE: float = float(os.getenv("MAX_POSITION_SIZE", "0.1"))  # 10% of capital
    MAX_DAILY_LOSS: float = float(os.getenv("MAX_DAILY_LOSS", "0.02"))  # 2% max daily loss
    
    # Data Collection
    DEFAULT_TIMEFRAME: str = os.getenv("DEFAULT_TIMEFRAME", "1h")
    BACKTEST_DAYS: int = int(os.getenv("BACKTEST_DAYS", "365"))
    SYMBOLS: list = None
    
    # ML Parameters
    TRAIN_TEST_SPLIT: float = float(os.getenv("TRAIN_TEST_SPLIT", "0.8"))
    MODEL_SAVE_PATH: str = os.getenv("MODEL_SAVE_PATH", "models/")
    
    # Risk Management
    STOP_LOSS_PCT: float = float(os.getenv("STOP_LOSS_PCT", "0.02"))
    TAKE_PROFIT_PCT: float = float(os.getenv("TAKE_PROFIT_PCT", "0.04"))
    MAX_DRAWDOWN: float = float(os.getenv("MAX_DRAWDOWN", "0.15"))
    
    def __post_init__(self):
        """Initialize after dataclass creation"""
        if self.SYMBOLS is None:
            self.SYMBOLS = ["BTC/USDT", "ETH/USDT", "SOL/USDT"]
        
        # Validate critical configurations
        if not self.EXCHANGE_API_KEY:
            logging.warning("EXCHANGE_API_KEY not set - trading disabled")
        if not self.FIREBASE_CREDENTIALS_PATH:
            raise ValueError("FIREBASE_CREDENTIALS_PATH must be set")

# Global configuration instance
config = TradingConfig()