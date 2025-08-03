# Claude AI Orchestrator - Setup Guide

## Prerequisites
- Python 3.10 or higher
- A Claude.ai account with an active session

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Claude session details (see below)

## Getting Claude Session Details

You'll need to obtain these values from your browser while logged into Claude.ai:

### 1. Cookie Header
- Open Claude.ai in your browser and log in
- Open Developer Tools (F12)
- Go to Network tab
- Refresh the page
- Find any request to `claude.ai/api`
- Copy the entire `Cookie` header value

### 2. User Agent
- In Developer Tools, go to Console
- Type: `navigator.userAgent`
- Copy the result

### 3. Organization ID
- While on Claude.ai, look at the URL
- It should contain something like `/org/{organization-id}/`
- Copy the organization ID

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Click "New Chat" to start a conversation

## Usage Notes

- Each "New Chat" creates a fresh conversation with Claude
- Messages are sent through your Claude.ai account
- The interface provides a clean, simple chat experience
- All conversations are proxied through your authenticated session

## Troubleshooting

- If you get authentication errors, your session may have expired
- Update the `.env` file with fresh session details
- Make sure all three environment variables are properly set
