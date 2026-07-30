document.addEventListener('DOMContentLoaded', function() {
    const chatMessages = document.getElementById('chat-messages');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const progressBar = document.getElementById('progress');
    const progressText = document.getElementById('progress-text');
    const downloadBtn = document.getElementById('download-btn');
    const restartBtn = document.getElementById('restart-btn');
    
    // Éléments du CV
    const cvName = document.getElementById('cv-name');
    const cvTitle = document.getElementById('cv-title');
    const cvContact = document.getElementById('cv-contact');
    const cvProfile = document.getElementById('cv-profile');
    const cvExperience = document.getElementById('cv-experience');
    const cvEducation = document.getElementById('cv-education');
    const cvSkills = document.getElementById('cv-skills');
    const cvOtherSection = document.getElementById('cv-other-section');
    const cvOther = document.getElementById('cv-other');
    
    const API_BASE_URL = 'http://localhost:5000/api';
    const USER_ID = 'user_' + Math.random().toString(36).substr(2, 9);
    let currentStep = 0;
    let completed = false;
    
    // Écouter le clic sur le bouton d'envoi
    sendBtn.addEventListener('click', handleUserInput);
    
    // Écouter la touche Entrée
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            handleUserInput();
        }
    });
    
    // Télécharger le CV
    downloadBtn.addEventListener('click', function() {
        window.location.href = `${API_BASE_URL}/download-cv/${USER_ID}`;
    });
    
    // Redémarrer le processus
    restartBtn.addEventListener('click', function() {
        fetch(`${API_BASE_URL}/restart/${USER_ID}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`Erreur HTTP: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            currentStep = data.step;
            completed = data.completed;
            updateProgress();
            
            // Réinitialiser l'aperçu du CV
            cvName.textContent = 'Votre nom';
            cvTitle.textContent = 'Poste recherché';
            cvContact.textContent = 'Email | Téléphone | Adresse';
            cvProfile.textContent = 'Votre résumé professionnel apparaîtra ici.';
            cvExperience.innerHTML = '<li>Vos expériences apparaîtront ici.</li>';
            cvEducation.innerHTML = '<li>Vos formations apparaîtront ici.</li>';
            cvSkills.innerHTML = '<li>Vos compétences apparaîtront ici.</li>';
            cvOtherSection.style.display = 'none';
            
            // Cacher les boutons
            downloadBtn.style.display = 'none';
            restartBtn.style.display = 'none';
            
            // Ajouter le message du bot
            appendMessage(data.response, 'bot');
        })
        .catch(error => {
            console.error('Error:', error);
            appendMessage("Désolé, une erreur s'est produite. Veuillez réessayer.", 'bot');
        });
    });
    
    function handleUserInput() {
        const message = userInput.value.trim();
        
        if (message === '') return;
        
        // Ajouter le message de l'utilisateur
        appendMessage(message, 'user');
        userInput.value = '';
        
        // Envoyer le message au backend
        sendMessageToBot(message);
    }
    
    function sendMessageToBot(message) {
        showTypingIndicator();
        
        fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                user_id: USER_ID,
                message: message
            })
        })
        .then(response => {
            console.log('Status de la réponse:', response.status);
            if (!response.ok) {
                throw new Error(`Erreur HTTP: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            removeTypingIndicator();
            
            currentStep = data.step;
            completed = data.completed;
            
            // Mettre à jour la barre de progression
            updateProgress();
            
            // Mettre à jour l'aperçu du CV
            updateCVPreview(data.cv_data);
            
            // Afficher les boutons si le CV est complété
            if (completed) {
                downloadBtn.style.display = 'block';
                restartBtn.style.display = 'block';
            }
            
            // Ajouter la réponse du bot
            appendMessage(data.response, 'bot');
        })
        .catch(error => {
            removeTypingIndicator();
            console.error('Erreur détaillée:', error);
            appendMessage("Désolé, une erreur de communication avec le serveur s'est produite. Veuillez vérifier que le serveur est en cours d'exécution sur le port 5000.", 'bot');
        });
    }
    
    function appendMessage(message, sender) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message');
        messageElement.classList.add(sender === 'bot' ? 'bot-message' : 'user-message');
        messageElement.textContent = message;
        chatMessages.appendChild(messageElement);
        scrollToBottom();
    }
    
    function showTypingIndicator() {
        const typingElement = document.createElement('div');
        typingElement.classList.add('message', 'bot-message', 'typing-indicator');
        typingElement.id = 'typing-indicator';
        
        for (let i = 0; i < 3; i++) {
            const dot = document.createElement('div');
            dot.classList.add('typing-dot');
            typingElement.appendChild(dot);
        }
        
        chatMessages.appendChild(typingElement);
        scrollToBottom();
    }
    
    function removeTypingIndicator() {
        const typingElement = document.getElementById('typing-indicator');
        if (typingElement) {
            typingElement.remove();
        }
    }
    
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    function updateProgress() {
        const progress = completed ? 100 : (currentStep / 11) * 100;
        progressBar.style.width = `${progress}%`;
        progressText.textContent = `${Math.round(progress)}%`;
    }
    
    function updateCVPreview(cvData) {
        if (cvData.nom) {
            cvName.textContent = cvData.nom;
        }
        if (cvData.poste) {
            cvTitle.textContent = cvData.poste;
        }
        
        if (cvData.email || cvData.telephone || cvData.adresse) {
            const contactParts = [];
            if (cvData.email) contactParts.push(cvData.email);
            if (cvData.telephone) contactParts.push(cvData.telephone);
            if (cvData.adresse) contactParts.push(cvData.adresse);
            cvContact.textContent = contactParts.join(' | ');
        }
        
        if (cvData.profile) {
            cvProfile.textContent = cvData.profile;
        }
        
        if (cvData.experiences && cvData.experiences.length > 0) {
            cvExperience.innerHTML = '';
            cvData.experiences.forEach(exp => {
                const li = document.createElement('li');
                li.textContent = exp;
                cvExperience.appendChild(li);
            });
        }
        
        if (cvData.formations && cvData.formations.length > 0) {
            cvEducation.innerHTML = '';
            cvData.formations.forEach(edu => {
                const li = document.createElement('li');
                li.textContent = edu;
                cvEducation.appendChild(li);
            });
        }
        
        if (cvData.competences && cvData.competences.length > 0) {
            cvSkills.innerHTML = '';
            cvData.competences.forEach(skill => {
                const li = document.createElement('li');
                li.textContent = skill;
                cvSkills.appendChild(li);
            });
        }
        
        if (cvData.autres) {
            cvOtherSection.style.display = 'block';
            cvOther.textContent = cvData.autres;
        }
    }

    // Test de connexion au serveur au chargement de la page
    fetch(`${API_BASE_URL}/health`)
        .then(response => {
            if (!response.ok) {
                throw new Error('Serveur non disponible');
            }
            return response.json();
        })
        .then(data => {
            console.log('Connexion au serveur réussie:', data);
        })
        .catch(error => {
            console.error('Impossible de se connecter au serveur:', error);
            appendMessage("Attention: Le serveur backend n'est pas accessible. Veuillez démarrer le serveur Flask sur le port 5000.", 'bot');
        });
});