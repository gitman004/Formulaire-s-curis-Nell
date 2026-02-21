document.addEventListener('DOMContentLoaded', () => {
    const userInput = document.getElementById('username');
    const passInput = document.getElementById('password');
    const msgBox = document.getElementById('messageBox');

    // Fonction utilitaire pour afficher les messages
    function showMessage(text, isError = false) {
        msgBox.textContent = text;
        msgBox.className = isError ? 'message msg-error' : 'message msg-success';
        msgBox.classList.remove('hidden');
    }

    // 1. BOUTON RESET
    document.getElementById('btnReset').addEventListener('click', () => {
        userInput.value = '';
        passInput.value = '';
        msgBox.classList.add('hidden');
    });

    // Fonction d'appel API (utilisée pour Login et Ajout)
    async function sendData(endpoint) {
        const username = userInput.value;
        const password = passInput.value;

        if(!username || !password) {
            showMessage("Veuillez remplir tous les champs", true);
            return;
        }

        try {
            const response = await fetch(endpoint, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            
            const data = await response.json();
            
            if (data.status === 'success') {
                showMessage(data.message, false);
            } else {
                showMessage(data.message, true); // Erreur venant du serveur
            }

        } catch (error) {
            showMessage("Erreur de connexion serveur", true);
        }
    }

    // 2. BOUTON VALIDER (Login)
    document.getElementById('btnLogin').addEventListener('click', () => {
        sendData('/api/login');
    });

    // 3. BOUTON AJOUT COMPTE
    document.getElementById('btnAdd').addEventListener('click', () => {
        sendData('/api/register');
    });
});