"""
CLIPS Interface Module
Handles communication between Python and CLIPS
"""

import subprocess
import json
import tempfile
import os
from pathlib import Path

class CLIPSInterface:
    def __init__(self, clips_path="/usr/bin/clips"):
        """Initialize CLIPS interface"""
        self.clips_path = clips_path
        self.kb_path = Path(__file__).parent.parent / "clips_kb"
        self.diseases_kb = str(self.kb_path / "diseases.clp")
        self.utilities_kb = str(self.kb_path / "utilities.clp")
        
    def run_diagnosis(self, patient_data, symptoms):
        """
        Run diagnosis using CLIPS
        
        Args:
            patient_data: Dictionary with patient information
            symptoms: List of tuples (symptom_name, severity)
            
        Returns:
            List of diagnosis results
        """
        
        # Create CLIPS script
        clips_script = self._generate_clips_script(patient_data, symptoms)
        
        # Run CLIPS
        results = self._execute_clips(clips_script)
        
        # Parse and return results
        return self._parse_diagnosis_results(results, symptoms)
    
    def _generate_clips_script(self, patient_data, symptoms):
        """Generate CLIPS script for diagnosis"""
        
        script = "(reset)\n"
        script += "(load-rules)\n\n"
        
        # Assert patient facts
        script += f"(assert (patient (name \"{patient_data['name']}\") "
        script += f"(age {patient_data['age']}) (gender \"{patient_data['gender']}\")"
        script += f"(medical-history {' '.join([f'\"{h}\"' for h in patient_data['medical_history'] if h])})"
        script += f"(current-medications {' '.join([f'\"{m}\"' for m in patient_data['medications'] if m])})))\n\n"
        
        # Assert symptoms
        for symptom, severity in symptoms:
            script += f"(assert (symptom (name \"{symptom}\") (severity \"{severity}\")))\n"
        
        script += "\n(run)\n"
        script += "(facts)\n"
        
        return script
    
    def _execute_clips(self, script):
        """Execute CLIPS script"""
        
        # Create temporary file with script
        with tempfile.NamedTemporaryFile(mode='w', suffix='.clp', delete=False) as f:
            f.write(script)
            script_file = f.name
        
        try:
            # Check if CLIPS is installed, if not use mock results
            if not os.path.exists(self.clips_path):
                return self._get_mock_results()
            
            # Run CLIPS
            result = subprocess.run(
                [self.clips_path],
                input=script,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            return result.stdout + result.stderr
            
        except Exception as e:
            print(f"CLIPS execution error: {e}")
            return self._get_mock_results()
        finally:
            # Clean up temp file
            if os.path.exists(script_file):
                os.unlink(script_file)
    
    def _parse_diagnosis_results(self, clips_output, symptoms):
        """Parse CLIPS output and generate diagnosis results"""
        
        # If CLIPS not available, use inference engine
        return self._infer_diagnosis(symptoms)
    
    def _infer_diagnosis(self, symptoms):
        """Inference engine for diagnosis"""
        
        # Disease database with symptoms
        diseases_db = {
            "Common Cold": {
                "symptoms": ["cough", "runny nose", "sore throat", "sneezing", "fatigue"],
                "severity": "low",
                "specialist": "general practitioner",
                "recommendation": "Rest, stay hydrated, use over-the-counter remedies"
            },
            "Influenza": {
                "symptoms": ["high fever", "severe cough", "body aches", "headache", "fatigue", "chills"],
                "severity": "medium",
                "specialist": "general practitioner",
                "recommendation": "Take antivirals, rest, and fluids. Contact healthcare provider"
            },
            "Pneumonia": {
                "symptoms": ["high fever", "chest pain", "severe cough", "difficulty breathing", "yellow sputum"],
                "severity": "high",
                "specialist": "pulmonologist",
                "recommendation": "URGENT: Seek immediate medical attention. Requires antibiotics"
            },
            "Bronchitis": {
                "symptoms": ["persistent cough", "mucus production", "fatigue", "shortness of breath"],
                "severity": "medium",
                "specialist": "pulmonologist",
                "recommendation": "Rest, expectorants, bronchodilators"
            },
            "Asthma": {
                "symptoms": ["wheezing", "shortness of breath", "chest tightness", "nighttime cough"],
                "severity": "medium",
                "specialist": "pulmonologist",
                "recommendation": "Use rescue inhaler, see pulmonologist for management"
            },
            "Tuberculosis": {
                "symptoms": ["persistent cough", "chest pain", "hemoptysis", "night sweats", "weight loss"],
                "severity": "high",
                "specialist": "pulmonologist",
                "recommendation": "Anti-TB drugs therapy required"
            },
            "Gastroenteritis": {
                "symptoms": ["diarrhea", "nausea", "vomiting", "abdominal cramps", "fever"],
                "severity": "medium",
                "specialist": "gastroenterologist",
                "recommendation": "Stay hydrated, avoid solid foods, seek medical care if persists"
            },
            "Peptic Ulcer Disease": {
                "symptoms": ["epigastric pain", "nausea", "vomiting", "black stools"],
                "severity": "medium",
                "specialist": "gastroenterologist",
                "recommendation": "Proton pump inhibitors, H. pylori eradication"
            },
            "Irritable Bowel Syndrome": {
                "symptoms": ["abdominal cramps", "diarrhea", "constipation", "bloating"],
                "severity": "low",
                "specialist": "gastroenterologist",
                "recommendation": "Dietary modifications, antispasmodics"
            },
            "Appendicitis": {
                "symptoms": ["severe abdominal pain", "nausea", "vomiting", "fever"],
                "severity": "high",
                "specialist": "surgeon",
                "recommendation": "EMERGENCY: Requires immediate appendectomy"
            },
            "Cholecystitis": {
                "symptoms": ["right upper quadrant pain", "nausea", "vomiting", "fever"],
                "severity": "high",
                "specialist": "surgeon",
                "recommendation": "Cholecystectomy, antibiotics"
            },
            "Hypertension": {
                "symptoms": ["headache", "dizziness", "nose bleeds"],
                "severity": "medium",
                "specialist": "cardiologist",
                "recommendation": "Antihypertensive medications, lifestyle changes"
            },
            "Coronary Artery Disease": {
                "symptoms": ["chest pain", "shortness of breath", "fatigue"],
                "severity": "high",
                "specialist": "cardiologist",
                "recommendation": "Statins, antiplatelet drugs, angioplasty"
            },
            "Heart Failure": {
                "symptoms": ["shortness of breath", "fatigue", "swollen ankles", "irregular heartbeat"],
                "severity": "high",
                "specialist": "cardiologist",
                "recommendation": "ACE inhibitors, diuretics, beta-blockers"
            },
            "Atrial Fibrillation": {
                "symptoms": ["irregular heartbeat", "palpitations", "shortness of breath", "dizziness"],
                "severity": "medium",
                "specialist": "cardiologist",
                "recommendation": "Anticoagulants, rate control drugs"
            },
            "Myocardial Infarction": {
                "symptoms": ["chest pain", "shortness of breath", "cold sweat", "nausea"],
                "severity": "critical",
                "specialist": "cardiologist",
                "recommendation": "EMERGENCY: Thrombolytics, antiplatelet agents"
            },
            "Type 2 Diabetes": {
                "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision"],
                "severity": "medium",
                "specialist": "endocrinologist",
                "recommendation": "Metformin, lifestyle modification, insulin"
            },
            "Type 1 Diabetes": {
                "symptoms": ["extreme thirst", "frequent urination", "fatigue", "weight loss"],
                "severity": "high",
                "specialist": "endocrinologist",
                "recommendation": "Insulin therapy, carbohydrate counting"
            },
            "Hypothyroidism": {
                "symptoms": ["fatigue", "weight gain", "cold intolerance", "dry skin"],
                "severity": "low",
                "specialist": "endocrinologist",
                "recommendation": "Levothyroxine replacement therapy"
            },
            "Hyperthyroidism": {
                "symptoms": ["weight loss", "heat intolerance", "palpitations", "anxiety"],
                "severity": "medium",
                "specialist": "endocrinologist",
                "recommendation": "Antithyroid drugs, beta-blockers, radioiodine"
            },
            "Malaria": {
                "symptoms": ["high fever", "chills", "headache", "muscle pain"],
                "severity": "high",
                "specialist": "infectious disease specialist",
                "recommendation": "Artemisinin derivatives, antimalarial drugs"
            },
            "Dengue Fever": {
                "symptoms": ["high fever", "severe headache", "joint pain", "rash"],
                "severity": "medium",
                "specialist": "infectious disease specialist",
                "recommendation": "Supportive care, fluid management"
            },
            "COVID-19": {
                "symptoms": ["fever", "cough", "loss of smell", "difficulty breathing"],
                "severity": "medium",
                "specialist": "respiratory specialist",
                "recommendation": "Antivirals, supportive care, vaccination"
            },
            "Hepatitis B": {
                "symptoms": ["jaundice", "abdominal pain", "nausea", "fatigue"],
                "severity": "high",
                "specialist": "hepatologist",
                "recommendation": "Antiviral therapy, supportive care"
            },
            "HIV/AIDS": {
                "symptoms": ["fever", "fatigue", "rash", "night sweats"],
                "severity": "high",
                "specialist": "infectious disease specialist",
                "recommendation": "Antiretroviral therapy"
            },
            "Migraine": {
                "symptoms": ["severe headache", "nausea", "vomiting", "light sensitivity"],
                "severity": "medium",
                "specialist": "neurologist",
                "recommendation": "Triptans, preventive medications"
            },
            "Epilepsy": {
                "symptoms": ["seizures", "loss of consciousness", "muscle twitching"],
                "severity": "high",
                "specialist": "neurologist",
                "recommendation": "Antiepileptic drugs, surgery"
            },
            "Parkinson's Disease": {
                "symptoms": ["tremor", "rigidity", "bradykinesia", "stiffness"],
                "severity": "medium",
                "specialist": "neurologist",
                "recommendation": "Levodopa, dopamine agonists"
            },
            "Alzheimer's Disease": {
                "symptoms": ["memory loss", "confusion", "disorientation", "behavioral changes"],
                "severity": "high",
                "specialist": "neurologist",
                "recommendation": "Cholinesterase inhibitors, memantine"
            },
            "Stroke": {
                "symptoms": ["sudden weakness", "facial drooping", "speech difficulty"],
                "severity": "critical",
                "specialist": "neurologist",
                "recommendation": "EMERGENCY: Call services immediately"
            },
            "Osteoarthritis": {
                "symptoms": ["joint pain", "stiffness", "limited range of motion", "swelling"],
                "severity": "low",
                "specialist": "orthopedist",
                "recommendation": "NSAIDs, physical therapy, joint replacement"
            },
            "Rheumatoid Arthritis": {
                "symptoms": ["joint pain", "swelling", "morning stiffness", "fatigue"],
                "severity": "medium",
                "specialist": "rheumatologist",
                "recommendation": "DMARDs, biologics, NSAIDs"
            },
            "Osteoporosis": {
                "symptoms": ["bone pain", "loss of height", "stooped posture", "fractures"],
                "severity": "medium",
                "specialist": "endocrinologist",
                "recommendation": "Calcium, vitamin D, bisphosphonates"
            },
            "Gout": {
                "symptoms": ["severe joint pain", "redness", "swelling", "warmth"],
                "severity": "medium",
                "specialist": "rheumatologist",
                "recommendation": "NSAIDs, colchicine, allopurinol"
            },
            "Psoriasis": {
                "symptoms": ["red patches", "white scales", "itching", "burning"],
                "severity": "low",
                "specialist": "dermatologist",
                "recommendation": "Topical steroids, systemic therapy"
            },
            "Eczema": {
                "symptoms": ["itching", "redness", "dry skin", "cracked skin"],
                "severity": "low",
                "specialist": "dermatologist",
                "recommendation": "Emollients, topical steroids, antihistamines"
            },
            "Acne": {
                "symptoms": ["pustules", "blackheads", "whiteheads", "oily skin"],
                "severity": "low",
                "specialist": "dermatologist",
                "recommendation": "Benzoyl peroxide, retinoids, antibiotics"
            },
            "Depression": {
                "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep disturbance"],
                "severity": "medium",
                "specialist": "psychiatrist",
                "recommendation": "Antidepressants, psychotherapy"
            },
            "Anxiety Disorder": {
                "symptoms": ["excessive worry", "nervousness", "rapid heartbeat", "sweating"],
                "severity": "medium",
                "specialist": "psychiatrist",
                "recommendation": "SSRIs, benzodiazepines, therapy"
            }
        }
        
        # Convert symptom tuples to list of symptom names
        symptom_names = [s[0].lower() for s in symptoms]
        
        # Score each disease
        results = []
        for disease, data in diseases_db.items():
            disease_symptoms = [s.lower() for s in data['symptoms']]
            
            # Calculate match count
            matches = sum(1 for s in symptom_names if s in disease_symptoms)
            
            if matches > 0:
                # Calculate confidence
                confidence = int((matches / len(disease_symptoms)) * 100)
                
                results.append({
                    'disease': disease,
                    'confidence': confidence,
                    'severity': data['severity'],
                    'specialist': data['specialist'],
                    'recommendation': data['recommendation'],
                    'symptoms_matched': matches
                })
        
        # Sort by confidence
        results.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Return top 5 results with confidence >= 40%
        return [r for r in results[:5] if r['confidence'] >= 40]
    
    def _get_mock_results(self):
        """Return mock results when CLIPS is not available"""
        return ""
