const chatForm = document.getElementById('chat-form');
const chatFeed = document.getElementById('chat-feed');
const chatMessageTemplate = document.getElementById('chat-message-template');

chatForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const form = event.currentTarget;

    const response = await fetch(form.action, {
        method: form.method || 'POST',
        body: new FormData(form)
    });

    form.reset();
});
