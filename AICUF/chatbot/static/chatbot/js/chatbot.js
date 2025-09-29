// Display message function that correctly handles HTML content
function displayMessage(sender, message) {
    const msgBox = document.getElementById('chat-messages');
    const msg = document.createElement('div');
   
    if (sender === 'user') {
        msg.className = 'user-message chatbot-message';
        // For user messages, we don't need HTML rendering
        msg.textContent = message;
    } else {
        msg.className = 'bot-message chatbot-message';
        // For bot messages, we use innerHTML to render the HTML properly
        msg.innerHTML = message;
    }
   
    msgBox.appendChild(msg);
    msgBox.scrollTop = msgBox.scrollHeight;
   
    // Apply additional styling to ensure bot messages display properly
    if (sender === 'bot') {
        const links = msg.querySelectorAll('a');
        links.forEach(link => {
            link.style.color = '#0066cc';
            link.style.textDecoration = 'underline';
        });
       
        const lists = msg.querySelectorAll('ul, ol');
        lists.forEach(list => {
            list.style.paddingLeft = '20px';
        });
    }
}


document.getElementById('chat-toggle-btn').onclick = function() {
    const popup = document.getElementById('chat-popup');
    popup.style.display = popup.style.display === 'none' || popup.style.display === '' ? 'flex' : 'none';
};


function sendMessage() {
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    if (!message) return;


    displayMessage('user', message);
    input.value = '';
   
    // Show typing indicator
    showTypingIndicator();


    fetch('/chatbot/ask/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCSRFToken()
        },
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {
        // Hide typing indicator
        hideTypingIndicator();
        displayMessage('bot', data.reply);
    })
    .catch(() => {
        // Hide typing indicator
        hideTypingIndicator();
        displayMessage('bot', 'Sorry, something went wrong.');
    });
}


// Add typing indicator to show the bot is "thinking"
function showTypingIndicator() {
    const msgBox = document.getElementById('chat-messages');
    const indicator = document.createElement('div');
    indicator.id = 'typing-indicator';
    indicator.className = 'bot-message chatbot-message';
    indicator.innerHTML = '<span class="typing-dot">.</span><span class="typing-dot">.</span><span class="typing-dot">.</span>';
    indicator.style.width = 'auto';
    indicator.style.padding = '8px 16px';
    msgBox.appendChild(indicator);
    msgBox.scrollTop = msgBox.scrollHeight;
}


function hideTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) {
        indicator.remove();
    }
}


function getCSRFToken() {
    let cookieValue = null;
    const cookies = document.cookie.split(';');
    for (let cookie of cookies) {
        if (cookie.trim().startsWith('csrftoken=')) {
            cookieValue = cookie.trim().substring('csrftoken='.length);
        }
    }
    return cookieValue;
}


// Add event listeners when document is loaded
document.addEventListener('DOMContentLoaded', function() {
    const sendButton = document.getElementById('chat-send');
    if (sendButton) {
        sendButton.addEventListener('click', sendMessage);
    }
   
    const chatInput = document.getElementById('chat-input');
    if (chatInput) {
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    }
});
