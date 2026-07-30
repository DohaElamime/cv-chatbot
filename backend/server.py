from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from fpdf import FPDF
import tempfile

app = Flask(__name__)
CORS(app)  # Active CORS pour toutes les routes

# Chemin du fichier de données
DATA_FILE = 'cv_data.json'

# Charger les données existantes
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

# Sauvegarder les données
def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

# Questions pour le chatbot
QUESTIONS = [
    "Quel est votre nom complet?",
    "Quelle est votre adresse e-mail?",
    "Quel est votre numéro de téléphone?",
    "Quelle est votre adresse (ville, pays)?",
    "Quel poste recherchez-vous?",
    "Décrivez brièvement votre profil professionnel (3-4 lignes):",
    "Parlez-moi de votre expérience professionnelle (poste, entreprise, durée, description):",
    "Ajouter une autre expérience? (ou tapez 'non' pour passer à l'étape suivante)",
    "Quelle est votre formation? (diplôme, établissement, année):",
    "Ajouter une autre formation? (ou tapez 'non' pour passer à l'étape suivante)",
    "Quelles sont vos compétences? (séparées par des virgules):",
    "Avez-vous d'autres informations à ajouter? (langues, certifications, centres d'intérêt)"
]

# Générer un PDF à partir des données CV
def generate_pdf(cv_data):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Titre
    pdf.set_font("Arial", 'B', 20)
    pdf.cell(0, 10, cv_data.get('nom', ''), 0, 1, 'C')
    pdf.set_font("Arial", '', 14)
    pdf.cell(0, 10, cv_data.get('poste', ''), 0, 1, 'C')
    
    # Informations de contact
    pdf.set_font("Arial", '', 12)
    contact_info = f"{cv_data.get('email', '')} | {cv_data.get('telephone', '')} | {cv_data.get('adresse', '')}"
    pdf.cell(0, 10, contact_info, 0, 1, 'C')
    pdf.ln(10)
    
    # Profil
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Profil", 0, 1)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 8, cv_data.get('profile', ''))
    pdf.ln(5)
    
    # Expérience professionnelle
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Expérience Professionnelle", 0, 1)
    pdf.set_font("Arial", '', 12)
    for exp in cv_data.get('experiences', []):
        pdf.multi_cell(0, 8, f"- {exp}")
    pdf.ln(5)
    
    # Formation
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Formation", 0, 1)
    pdf.set_font("Arial", '', 12)
    for edu in cv_data.get('formations', []):
        pdf.multi_cell(0, 8, f"- {edu}")
    pdf.ln(5)
    
    # Compétences
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Compétences", 0, 1)
    pdf.set_font("Arial", '', 12)
    competences = ", ".join(cv_data.get('competences', []))
    pdf.multi_cell(0, 8, competences)
    
    # Autres informations
    if 'autres' in cv_data:
        pdf.ln(5)
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, "Autres Informations", 0, 1)
        pdf.set_font("Arial", '', 12)
        pdf.multi_cell(0, 8, cv_data.get('autres', ''))
    
    # Sauvegarder dans un fichier temporaire
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
    pdf.output(temp_file.name)
    return temp_file.name

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        # Vérifier si la requête contient des données JSON
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
            
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Données JSON manquantes ou invalides'}), 400
            
        user_id = data.get('user_id', 'default')
        message = data.get('message', '')
        
        # Charger les données utilisateur
        all_data = load_data()
        user_data = all_data.get(user_id, {
            'step': 0,
            'cv_data': {},
            'completed': False
        })
        
        step = user_data.get('step', 0)
        cv_data = user_data.get('cv_data', {})
        completed = user_data.get('completed', False)
        
        # Si le CV est déjà complété
        if completed:
            return jsonify({
                'response': "Votre CV est déjà complété. Souhaitez-vous recommencer? (oui/non)",
                'step': step,
                'completed': completed
            })
        
        # Traiter la réponse de l'utilisateur (correction: if step >= 0 au lieu de if step > 0)
        if step >= 0:
            if message.lower() == 'non' and step in [7, 9]:
                # Passer à l'étape suivante si l'utilisateur dit 'non'
                step += 1
            else:
                # Traiter la réponse normalement
                if step == 0:
                    cv_data['nom'] = message
                elif step == 1:
                    cv_data['email'] = message
                elif step == 2:
                    cv_data['telephone'] = message
                elif step == 3:
                    cv_data['adresse'] = message
                elif step == 4:
                    cv_data['poste'] = message
                elif step == 5:
                    cv_data['profile'] = message
                elif step == 6:
                    if 'experiences' not in cv_data:
                        cv_data['experiences'] = []
                    cv_data['experiences'].append(message)
                elif step == 7:
                    if message.lower() != 'non':
                        cv_data['experiences'].append(message)
                        step = 6  # Rester à la même question pour les expériences
                elif step == 8:
                    if 'formations' not in cv_data:
                        cv_data['formations'] = []
                    cv_data['formations'].append(message)
                elif step == 9:
                    if message.lower() != 'non':
                        cv_data['formations'].append(message)
                        step = 8  # Rester à la même question pour les formations
                elif step == 10:
                    cv_data['competences'] = [s.strip() for s in message.split(',')]
                elif step == 11:
                    cv_data['autres'] = message
                
                # Passer à l'étape suivante
                if not (step in [6, 8] and message.lower() != 'non'):
                    step += 1
        
        # Vérifier si le questionnaire est terminé
        if step >= len(QUESTIONS):
            completed = True
            response = "Merci! Votre CV est maintenant complet. Vous pouvez le télécharger."
        else:
            response = QUESTIONS[step]
        
        # Sauvegarder les données utilisateur
        user_data['step'] = step
        user_data['cv_data'] = cv_data
        user_data['completed'] = completed
        all_data[user_id] = user_data
        save_data(all_data)
        
        return jsonify({
            'response': response,
            'step': step,
            'completed': completed,
            'cv_data': cv_data
        })
    
    except Exception as e:
        print(f"Erreur dans /api/chat: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': 'Erreur interne du serveur'}), 500

@app.route('/api/download-cv/<user_id>', methods=['GET'])
def download_cv(user_id):
    try:
        # Charger les données utilisateur
        all_data = load_data()
        user_data = all_data.get(user_id, {})
        
        if not user_data or not user_data.get('completed', False):
            return jsonify({'error': 'CV non trouvé ou non complété'}), 404
        
        # Générer le PDF
        pdf_path = generate_pdf(user_data['cv_data'])
        
        # Envoyer le fichier
        return send_file(
            pdf_path,
            as_attachment=True,
            download_name=f"CV_{user_data['cv_data'].get('nom', 'user')}.pdf",
            mimetype='application/pdf'
        )
    
    except Exception as e:
        print(f"Erreur dans /api/download-cv: {str(e)}")
        return jsonify({'error': 'Erreur lors de la génération du PDF'}), 500

@app.route('/api/restart/<user_id>', methods=['POST'])
def restart(user_id):
    try:
        # Réinitialiser les données utilisateur
        all_data = load_data()
        if user_id in all_data:
            all_data[user_id] = {
                'step': 0,
                'cv_data': {},
                'completed': False
            }
            save_data(all_data)
        
        return jsonify({
            'response': QUESTIONS[0],
            'step': 0,
            'completed': False
        })
    
    except Exception as e:
        print(f"Erreur dans /api/restart: {str(e)}")
        return jsonify({'error': 'Erreur lors de la réinitialisation'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'OK', 'message': 'Serveur en fonctionnement'})

if __name__ == '__main__':
    # Créer le fichier de données s'il n'existe pas
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, ensure_ascii=False)
    
    app.run(debug=True, port=5000, host='0.0.0.0')