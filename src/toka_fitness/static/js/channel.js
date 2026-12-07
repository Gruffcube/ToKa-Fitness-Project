const chatForm = document.getElementById('chat-form');
const chatFeed = document.getElementById('chat-feed');
const chatMessageTemplate = document.getElementById('chat-message-template');

const BOTTOM_THRESHOLD_PX = 40;

let pollTimerId = null;
const optimisticMessages = [];

function isNearBottom() {
    const distanceFromBottom =
        chatFeed.scrollHeight - chatFeed.scrollTop - chatFeed.clientHeight;
    return distanceFromBottom <= BOTTOM_THRESHOLD_PX;
}

function scrollToBottom() {
    chatFeed.scrollTop = chatFeed.scrollHeight;
}

function isMessageFromSelf(message, isSelf = false) {
    if (isSelf || Boolean(message.is_self)) {
        return true;
    }

    if (
        window.userId !== undefined &&
        window.userId !== null &&
        message.sender_id !== undefined &&
        message.sender_id !== null
    ) {
        return String(message.sender_id) === String(window.userId);
    }

    if (window.currentUserName && message.sender_name === window.currentUserName) {
        return true;
    }

    return false;
}

function createMessageElement(message, isSelf = false) {
    const clone = chatMessageTemplate.content.cloneNode(true);
    const messageEl = clone.querySelector('.chat-message');
    const fromSelf = isMessageFromSelf(message, isSelf);

    if (message.id !== undefined && message.id !== null) {
        messageEl.dataset.messageId = message.id;
    }

    messageEl.dataset.isSelf = String(fromSelf);

    clone.querySelector('.chat-author').textContent = message.sender_name;
    clone.querySelector('.chat-timestamp').textContent = message.timestamp ?? '';
    clone.querySelector('.chat-body').textContent = message.content;

    return clone;
}

function appendMessage(message, isSelf = false, forceScroll = false) {
    if (!message || !message.content) return;

    if (message.id !== undefined && chatFeed.querySelector(`[data-message-id="${message.id}"]`)) {
        return;
    }

    const shouldScroll = forceScroll || isNearBottom();
    chatFeed.append(createMessageElement(message, isSelf));

    if (shouldScroll) {
        scrollToBottom();
    }
}

function renderMessages(messages) {
    if (!Array.isArray(messages)) return;

    const wasAtBottom = isNearBottom();

    // Reverse so oldest is at the top and newest is at the bottom
    const chronologicalMessages = [...messages].reverse();

    // Remove optimistic items that now appear in the server response
    for (let i = optimisticMessages.length - 1; i >= 0; i--) {
        const opt = optimisticMessages[i];
        const existsOnServer = chronologicalMessages.some((m) => {
            const sameContent = m.content === opt.content;
            const sameSenderId =
                opt.sender_id !== undefined &&
                m.sender_id !== undefined &&
                String(m.sender_id) === String(opt.sender_id);
            const sameSenderName = m.sender_name === opt.sender_name;
            return sameContent && (sameSenderId || sameSenderName);
        });

        if (existsOnServer) {
            optimisticMessages.splice(i, 1);
        }
    }

    const fragment = document.createDocumentFragment();

    chronologicalMessages.forEach((message) => {
        fragment.append(createMessageElement(message, false));
    });

    // Keep any still-pending optimistic messages at the bottom
    optimisticMessages.forEach((opt) => {
        fragment.append(createMessageElement(opt, true));
    });

    chatFeed.replaceChildren(fragment);

    if (wasAtBottom) {
        scrollToBottom();
    }
}

async function fetchMessages() {
    const response = await fetch(`/api/channels/${window.channelId}`, {
        method: 'GET',
    });

    let messages;

    if (response.ok) {
        messages = await response.json();
        renderMessages(messages);
    }

    return messages;
}

async function pollMessages() {
    await fetchMessages();
    pollTimerId = setTimeout(pollMessages, 1500);
}

chatForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const form = event.currentTarget;
    const formData = new FormData(form);
    const typedContent = (formData.get('message') ?? '').toString().trim();

    if (!typedContent) return;

    const response = await fetch(form.action, {
        method: form.method || 'POST',
        body: formData
    });

    if (response.ok) {
        const optimisticMessage = {
            content: typedContent,
            sender_id: window.userId,
            sender_name: window.currentUserName || 'You'
        };

        optimisticMessages.push(optimisticMessage);
        appendMessage(optimisticMessage, true, true);
        form.reset();

        clearTimeout(pollTimerId);
        pollMessages();
    }
});

pollMessages();