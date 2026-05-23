"""
KADS - Knowledge Acquisition and Documentation Structuring
For systematic knowledge acquisition from medical experts
"""

import json
from datetime import datetime
from pathlib import Path

class KADSFramework:
    """KADS framework for knowledge acquisition"""
    
    def __init__(self):
        self.knowledge_base = {}
        self.expert_sessions = []
        
    def create_task_model(self, task_name, description):
        """Create a task model for knowledge acquisition"""
        return {
            'task_name': task_name,
            'description': description,
            'created_at': datetime.now().isoformat(),
            'sub_tasks': [],
            'knowledge_elements': []
        }
    
    def create_domain_model(self, domain_name):
        """Create a domain model for medical knowledge"""
        return {
            'domain_name': domain_name,
            'entities': {},
            'relationships': {},
            'constraints': [],
            'rules': []
        }
    
    def create_inference_model(self):
        """Create an inference model for diagnosis reasoning"""
        return {
            'inference_types': {
                'initial_diagnosis': {
                    'description': 'Initial diagnosis based on symptoms',
                    'inputs': ['symptoms'],
                    'outputs': ['possible_diseases']
                },
                'differential_diagnosis': {
                    'description': 'Narrow down diagnosis options',
                    'inputs': ['symptoms', 'test_results', 'patient_history'],
                    'outputs': ['primary_diagnosis', 'secondary_diagnoses']
                },
                'risk_assessment': {
                    'description': 'Assess severity and risk level',
                    'inputs': ['disease', 'patient_factors', 'comorbidities'],
                    'outputs': ['risk_level', 'urgency']
                },
                'treatment_planning': {
                    'description': 'Recommend treatment options',
                    'inputs': ['diagnosis', 'patient_factors', 'contraindications'],
                    'outputs': ['treatment_options', 'follow_up_plan']
                }
            },
            'control_rules': [
                'Collect symptoms first',
                'Perform differential diagnosis',
                'Assess risk and urgency',
                'Recommend treatment and follow-up'
            ]
        }
    
    def document_medical_knowledge(self, disease_name, expert_data):
        """Document medical knowledge from expert"""
        knowledge_entry = {
            'disease': disease_name,
            'documented_at': datetime.now().isoformat(),
            'symptoms': expert_data.get('symptoms', []),
            'diagnostic_tests': expert_data.get('tests', []),
            'risk_factors': expert_data.get('risk_factors', []),
            'treatment_options': expert_data.get('treatments', []),
            'prognosis': expert_data.get('prognosis', ''),
            'specialist': expert_data.get('specialist', ''),
            'reliability_score': expert_data.get('reliability', 0),
            'notes': expert_data.get('notes', '')
        }
        
        self.knowledge_base[disease_name] = knowledge_entry
        return knowledge_entry
    
    def validate_knowledge(self, disease_name):
        """Validate acquired knowledge"""
        if disease_name not in self.knowledge_base:
            return False, "Disease not found in knowledge base"
        
        entry = self.knowledge_base[disease_name]
        
        validation_results = {
            'disease': disease_name,
            'has_symptoms': len(entry['symptoms']) > 0,
            'has_tests': len(entry['diagnostic_tests']) > 0,
            'has_risk_factors': len(entry['risk_factors']) > 0,
            'has_treatments': len(entry['treatment_options']) > 0,
            'has_prognosis': len(entry['prognosis']) > 0,
            'reliability_score': entry['reliability_score']
        }
        
        is_valid = all([
            validation_results['has_symptoms'],
            validation_results['has_tests'],
            validation_results['has_risk_factors'],
            validation_results['has_treatments']
        ])
        
        return is_valid, validation_results
    
    def export_knowledge_base(self, filename='knowledge_base.json'):
        """Export knowledge base to file"""
        with open(filename, 'w') as f:
            json.dump(self.knowledge_base, f, indent=2)
        return filename
    
    def import_knowledge_base(self, filename):
        """Import knowledge base from file"""
        with open(filename, 'r') as f:
            self.knowledge_base = json.load(f)
        return len(self.knowledge_base)
    
    def generate_documentation(self):
        """Generate comprehensive documentation"""
        doc = {
            'title': 'Medical Knowledge Base Documentation',
            'generated_at': datetime.now().isoformat(),
            'total_diseases': len(self.knowledge_base),
            'diseases': []
        }
        
        for disease, data in self.knowledge_base.items():
            doc['diseases'].append({
                'name': disease,
                'symptoms_count': len(data['symptoms']),
                'tests_count': len(data['diagnostic_tests']),
                'reliability': data['reliability_score']
            })
        
        return doc

class ExpertSession:
    """Manage expert knowledge acquisition session"""
    
    def __init__(self, expert_name, specialty):
        self.expert_name = expert_name
        self.specialty = specialty
        self.session_start = datetime.now()
        self.acquired_knowledge = []
    
    def add_knowledge_point(self, knowledge_point):
        """Add a knowledge point from expert"""
        self.acquired_knowledge.append({
            'content': knowledge_point,
            'timestamp': datetime.now().isoformat(),
            'verified': False
        })
    
    def verify_knowledge(self, index):
        """Mark knowledge point as verified"""
        if 0 <= index < len(self.acquired_knowledge):
            self.acquired_knowledge[index]['verified'] = True
            return True
        return False
    
    def get_session_report(self):
        """Generate session report"""
        verified_count = sum(1 for kp in self.acquired_knowledge if kp['verified'])
        
        return {
            'expert': self.expert_name,
            'specialty': self.specialty,
            'session_date': self.session_start.isoformat(),
            'knowledge_points_acquired': len(self.acquired_knowledge),
            'knowledge_points_verified': verified_count,
            'completion_percentage': (verified_count / len(self.acquired_knowledge) * 100) 
                                     if self.acquired_knowledge else 0
        }
