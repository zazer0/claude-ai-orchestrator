import os
import json
import requests
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

class ClaudeProxy:
    def __init__(self):
        self.base_url = "https://claude.ai/api"
        self.cookie_header = os.getenv('CLAUDE_COOKIE_HEADER')
        self.user_agent = os.getenv('CLAUDE_USER_AGENT')
        self.organization_id = os.getenv('CLAUDE_ORGANIZATION_ID')
        
        if not all([self.cookie_header, self.user_agent, self.organization_id]):
            raise ValueError("Missing required environment variables. Please check .env file.")
        
        self.headers = {
            'Cookie': self.cookie_header,
            'User-Agent': self.user_agent,
            'Content-Type': 'application/json',
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Referer': 'https://claude.ai/chat',
            'Origin': 'https://claude.ai',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin'
        }
    
    def create_chat(self, name: Optional[str] = None) -> Dict[str, Any]:
        """Create a new chat conversation"""
        url = f"{self.base_url}/organizations/{self.organization_id}/chat_conversations"
        
        payload = {}
        if name:
            payload['name'] = name
        
        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()
    
    def send_message(self, conversation_id: str, message: str, model: str = "claude-3-5-sonnet-20241022") -> Dict[str, Any]:
        """Send a message to a conversation"""
        url = f"{self.base_url}/organizations/{self.organization_id}/chat_conversations/{conversation_id}/completion"
        
        payload = {
            "prompt": message,
            "timezone": "America/New_York",
            "model": model,
            "attachments": []
        }
        
        response = requests.post(url, headers=self.headers, json=payload, stream=True)
        response.raise_for_status()
        
        result = {"response": "", "conversation_id": conversation_id}
        
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8')
                if line_str.startswith('data: '):
                    try:
                        data = json.loads(line_str[6:])
                        if data.get('type') == 'completion' and 'completion' in data:
                            result['response'] += data['completion']
                    except json.JSONDecodeError:
                        continue
        
        return result
    
    def get_chat_history(self, conversation_id: str) -> Dict[str, Any]:
        """Get chat conversation history"""
        url = f"{self.base_url}/organizations/{self.organization_id}/chat_conversations/{conversation_id}"
        
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def delete_chat(self, conversation_id: str) -> bool:
        """Delete a chat conversation"""
        url = f"{self.base_url}/organizations/{self.organization_id}/chat_conversations/{conversation_id}"
        
        response = requests.delete(url, headers=self.headers)
        return response.status_code == 204