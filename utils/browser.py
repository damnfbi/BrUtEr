import requests
import random
import re
from fake_useragent import UserAgent

class BrowserSession:
    def __init__(self):
        self.session = requests.Session()
        self.ua = UserAgent()
        self.headers = self._get_default_headers()
        self.cookies = {}
        
    def _get_default_headers(self):
        return {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://www.instagram.com',
            'referer': 'https://www.instagram.com/',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'x-requested-with': 'XMLHttpRequest',
            'x-ig-app-id': '936619743392459',
        }
    
    def get_csrf_token(self):

        try:
            headers = self.headers.copy()
            headers['user-agent'] = self.ua.random
            
            print("[*] Fetching CSRF token from Instagram...")
            response = self.session.get(
                'https://www.instagram.com/',
                headers=headers,
                timeout=10
            )
            

            csrf_token = self.session.cookies.get('csrftoken')
            if csrf_token:
                self.cookies['csrftoken'] = csrf_token
                self.headers['x-csrftoken'] = csrf_token
                print(f"[+] CSRF token found: {csrf_token[:10]}...")
                return csrf_token
            

            if 'csrf_token' in response.text:
                match = re.search(r'"csrf_token":"([^"]+)"', response.text)
                if match:
                    csrf_token = match.group(1)
                    self.cookies['csrftoken'] = csrf_token
                    self.headers['x-csrftoken'] = csrf_token
                    print(f"[+] CSRF token found in HTML: {csrf_token[:10]}...")
                    return csrf_token
                    
        except Exception as e:
            print(f"[-] Error getting CSRF token: {e}")
        
        print("[-] Could not extract CSRF token")
        return None
    
    def update_headers(self):

        self.headers['user-agent'] = self.ua.random
        
    def get_session_data(self):

        self.update_headers()
        csrf_token = self.get_csrf_token()
        
        if not csrf_token:
            csrf_token = "missing_csrf_token"
            
        return {
            'session': self.session,
            'headers': self.headers.copy(),
            'cookies': self.cookies.copy(),
            'csrf_token': csrf_token
        }