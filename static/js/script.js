document.addEventListener('DOMContentLoaded', function() {
    const channelSelect = document.getElementById('channel');
    
    // Field Containers
    const emailFields = document.getElementById('email-fields');
    const smsFields = document.getElementById('sms-fields');
    const pushFields = document.getElementById('push-fields');
    const messageGroup = document.getElementById('message-group');

    // Inputs inside containers
    const emailInput = document.getElementById('email');
    const phoneInput = document.getElementById('phone');
    const userIdInput = document.getElementById('user_id');

    function updateFields() {
        const selected = channelSelect.value;
        
        // Hide all specific fields first
        emailFields.classList.add('hidden');
        smsFields.classList.add('hidden');
        pushFields.classList.add('hidden');
        
        // Remove required attribute initially
        emailInput.removeAttribute('required');
        phoneInput.removeAttribute('required');
        userIdInput.removeAttribute('required');

        // Show relevant fields and make them required
        if (selected === 'email') {
            emailFields.classList.remove('hidden');
            emailInput.setAttribute('required', 'required');
            messageGroup.classList.remove('hidden');
        } else if (selected === 'sms') {
            smsFields.classList.remove('hidden');
            phoneInput.setAttribute('required', 'required');
            messageGroup.classList.remove('hidden');
        } else if (selected === 'push') {
            pushFields.classList.remove('hidden');
            userIdInput.setAttribute('required', 'required');
            messageGroup.classList.remove('hidden');
        } else {
            // No selection
            messageGroup.classList.add('hidden');
        }
    }

    // Listen for changes on the channel dropdown
    channelSelect.addEventListener('change', updateFields);

    // Initial call to set correct state if page reloads with pre-filled form
    if (channelSelect.value) {
        updateFields();
    }
});
