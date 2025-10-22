import os
import sys

class PasswordLoader:
    def __init__(self, password_file):
        self.password_file = password_file
        self.passwords = []
        self.total_passwords = 0
        
    def load_passwords(self):

        if not os.path.exists(self.password_file):
            raise FileNotFoundError(f"Password file not found: {self.password_file}")
            
        try:
            with open(self.password_file, 'r', encoding='utf-8', errors='ignore') as f:
                self.passwords = [line.strip() for line in f if line.strip()]
                
            self.total_passwords = len(self.passwords)
            return self.passwords
            
        except Exception as e:
            raise Exception(f"Error reading password file: {e}")
    
    def get_password_count(self):

        return self.total_passwords
    
    def validate_file(self):

        if not os.path.exists(self.password_file):
            return False, f"File does not exist: {self.password_file}"
            
        if os.path.getsize(self.password_file) == 0:
            return False, f"File is empty: {self.password_file}"
            
        return True, "File is valid"