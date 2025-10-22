import logging
import sys
from datetime import datetime

class Logger:
    def __init__(self, log_file=None):
        self.logger = logging.getLogger('BrUtEr')
        self.logger.setLevel(logging.INFO)
        

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        

        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.INFO)
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
    
    def info(self, message):
        self.logger.info(message)
    
    def warning(self, message):
        self.logger.warning(message)
    
    def error(self, message):
        self.logger.error(message)
    
    def success(self, message):
        self.logger.info(f"SUCCESS: {message}")
    
    def found(self, message):
        self.logger.info(f"✓ FOUND: {message}")