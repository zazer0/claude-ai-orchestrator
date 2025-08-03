class ChatApp {
    constructor() {
        this.sessionId = null;
        this.conversationId = null;
        this.initElements();
        this.attachEventListeners();
    }

    initElements() {
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.newChatBtn = document.getElementById('newChatBtn');
    }

    attachEventListeners() {
        this.newChatBtn.addEventListener('click', () => this.createNewChat());
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
    }

    async createNewChat() {
        try {
            this.showLoading();
            
            const response = await fetch('/api/create_chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.sessionId = data.session_id;
                this.conversationId = data.conversation_id;
                this.clearChat();
                this.enableInput();
                this.addSystemMessage('New chat created. Start typing your message!');
            } else {
                this.showError('Failed to create new chat: ' + data.message);
            }
        } catch (error) {
            this.showError('Error creating chat: ' + error.message);
        } finally {
            this.hideLoading();
        }
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        
        if (!message || !this.sessionId) {
            return;
        }

        this.messageInput.value = '';
        this.addMessage(message, 'user');
        this.disableInput();
        this.showTypingIndicator();

        try {
            const response = await fetch('/api/send_message', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    session_id: this.sessionId
                })
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.hideTypingIndicator();
                this.addMessage(data.response, 'assistant');
            } else {
                this.hideTypingIndicator();
                this.showError('Failed to send message: ' + data.message);
            }
        } catch (error) {
            this.hideTypingIndicator();
            this.showError('Error sending message: ' + error.message);
        } finally {
            this.enableInput();
        }
    }

    addMessage(content, role) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;
        
        const labelDiv = document.createElement('div');
        labelDiv.className = 'message-label';
        labelDiv.textContent = role === 'user' ? 'You' : 'Claude';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = content;
        
        messageDiv.appendChild(labelDiv);
        messageDiv.appendChild(contentDiv);
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    addSystemMessage(content) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message assistant';
        messageDiv.style.fontStyle = 'italic';
        messageDiv.textContent = content;
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    showTypingIndicator() {
        const indicator = document.createElement('div');
        indicator.className = 'typing-indicator';
        indicator.id = 'typingIndicator';
        indicator.innerHTML = '<span></span><span></span><span></span>';
        
        this.chatMessages.appendChild(indicator);
        this.scrollToBottom();
    }

    hideTypingIndicator() {
        const indicator = document.getElementById('typingIndicator');
        if (indicator) {
            indicator.remove();
        }
    }

    clearChat() {
        this.chatMessages.innerHTML = '';
    }

    enableInput() {
        this.messageInput.disabled = false;
        this.sendBtn.disabled = false;
        this.messageInput.focus();
    }

    disableInput() {
        this.messageInput.disabled = true;
        this.sendBtn.disabled = true;
    }

    showLoading() {
        this.newChatBtn.textContent = 'Creating...';
        this.newChatBtn.disabled = true;
    }

    hideLoading() {
        this.newChatBtn.textContent = 'New Chat';
        this.newChatBtn.disabled = false;
    }

    showError(message) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.textContent = message;
        
        this.chatMessages.appendChild(errorDiv);
        this.scrollToBottom();
        
        setTimeout(() => {
            errorDiv.remove();
        }, 5000);
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
}

// Initialize the app when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new ChatApp();
});