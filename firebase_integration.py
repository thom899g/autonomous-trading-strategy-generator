"""
Firebase Integration for state management and real-time data streaming.
Uses Firestore for document storage and Realtime Database for streaming.
"""
import logging
from typing import Dict, Any, Optional, List
import json
from datetime import datetime

try:
    import firebase_admin
    from firebase_admin import credentials, firestore, db
    from firebase_admin.exceptions import FirebaseError
    FIREBASE_AVAILABLE = True
except ImportError:
    logging.error("firebase-admin not installed. Install with: pip install firebase-admin")
    FIREBASE_AVAILABLE = False

from config import config


class FirebaseManager:
    """Manages Firebase connections and operations"""
    
    def __init__(self):
        """Initialize Firebase connection"""
        self.firebase_initialized = False
        self.db = None
        self.firestore_client = None
        
        if not FIREBASE_AVAILABLE:
            logging.error("Firebase not available - state management disabled")
            return
            
        try:
            # Check for credentials file
            import os
            if not os.path.exists(config.FIREBASE_CREDENTIALS_PATH):
                logging.error(f"Firebase credentials not found at {config.FIREBASE_CREDENTIALS_PATH}")
                return
            
            # Initialize Firebase app
            cred = credentials.Certificate(config.FIREBASE_CREDENTIALS_PATH)
            firebase_admin.initialize_app(cred, {
                'databaseURL': config.FIREBASE_DB_URL
            })
            
            self.firestore_client = firestore.client()
            self.db = db
            self.firebase_initialized = True
            logging.info("Firebase initialized successfully")
            
        except Exception as e:
            logging.error(f"Failed to initialize Firebase: {e}")
            self.firebase_initialized = False
    
    def save_trading_state(self, state_data: Dict[str, Any]) -> bool:
        """Save trading state to Firestore"""
        if not self.firebase_initialized:
            logging.warning("Firebase not initialized - state not saved")
            return False
            
        try:
            doc_ref = self.firestore_client.collection('trading_states').document()
            state_data['timestamp'] = datetime.utcnow().isoformat()
            doc_ref.set(state_data)
            logging.info(f"Trading state saved: {doc_ref.id}")
            return True
        except Exception as e:
            logging.error(f"Failed to save trading state: {e}")
            return False