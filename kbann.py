"""
KBANN - Knowledge-Based Artificial Neural Network
For learning from patient data to improve diagnosis accuracy
"""

import json
import math
from datetime import datetime
from collections import defaultdict

class KBANNNetwork:
    """
    Knowledge-Based Artificial Neural Network for medical diagnosis
    Combines expert knowledge with machine learning
    """
    
    def __init__(self):
        self.neurons = {}
        self.weights = defaultdict(float)
        self.training_data = []
        self.performance_metrics = {}
        
    def initialize_network(self, diseases):
        """Initialize neural network with disease neurons"""
        # Input layer - symptoms
        self.input_layer = {
            'symptoms': []
        }
        
        # Hidden layer - disease indicators
        self.hidden_layer = {
            disease: {
                'activation': 0.0,
                'threshold': 0.5,
                'weights': {}
            } for disease in diseases
        }
        
        # Output layer - diagnosis
        self.output_layer = {
            disease: 0.0 for disease in diseases
        }
    
    def set_symptom_activation(self, symptom, activation_value):
        """Set activation value for symptom input"""
        self.input_layer['symptoms'].append({
            'symptom': symptom,
            'activation': activation_value
        })
    
    def forward_propagate(self):
        """Forward propagation through network"""
        for disease in self.hidden_layer:
            # Calculate weighted sum
            weighted_sum = 0.0
            for symptom_data in self.input_layer['symptoms']:
                symptom = symptom_data['symptom']
                activation = symptom_data['activation']
                
                # Get weight from knowledge base
                weight_key = f"{disease}-{symptom}"
                weight = self.weights.get(weight_key, 0.5)
                
                weighted_sum += activation * weight
            
            # Apply activation function (sigmoid)
            self.hidden_layer[disease]['activation'] = self._sigmoid(weighted_sum)
        
        # Calculate output layer
        for disease in self.output_layer:
            self.output_layer[disease] = self.hidden_layer[disease]['activation']
        
        return self.output_layer
    
    def backward_propagate(self, expected_output, learning_rate=0.01):
        """Backward propagation for learning"""
        
        for disease in self.output_layer:
            # Calculate output error
            output_error = expected_output.get(disease, 0.0) - self.output_layer[disease]
            output_delta = output_error * self._sigmoid_derivative(self.output_layer[disease])
            
            # Update weights
            for symptom_data in self.input_layer['symptoms']:
                symptom = symptom_data['symptom']
                activation = symptom_data['activation']
                
                weight_key = f"{disease}-{symptom}"
                weight_change = learning_rate * output_delta * activation
                
                self.weights[weight_key] += weight_change
    
    def train(self, training_samples, epochs=100):
        """Train network with patient data"""
        
        for epoch in range(epochs):
            total_error = 0.0
            
            for sample in training_samples:
                # Reset input layer
                self.input_layer['symptoms'] = []
                
                # Set inputs from sample
                symptoms = sample['symptoms']
                for symptom in symptoms:
                    self.set_symptom_activation(symptom, 1.0)
                
                # Forward propagation
                self.forward_propagate()
                
                # Expected output
                expected = sample['diagnosis']
                expected_output = {d: (1.0 if d == expected else 0.0) 
                                 for d in self.output_layer.keys()}
                
                # Calculate error
                for disease in self.output_layer:
                    error = expected_output[disease] - self.output_layer[disease]
                    total_error += error ** 2
                
                # Backward propagation
                self.backward_propagate(expected_output)
            
            # Store training metrics
            if epoch % 10 == 0:
                self.performance_metrics[epoch] = total_error / len(training_samples)
    
    def predict(self, symptoms):
        """Predict diagnosis from symptoms"""
        
        # Reset input layer
        self.input_layer['symptoms'] = []
        
        # Set inputs
        for symptom in symptoms:
            self.set_symptom_activation(symptom, 1.0)
        
        # Forward propagation
        outputs = self.forward_propagate()
        
        # Sort by confidence
        predictions = sorted(
            [(disease, confidence) for disease, confidence in outputs.items()],
            key=lambda x: x[1],
            reverse=True
        )
        
        return predictions
    
    def _sigmoid(self, x):
        """Sigmoid activation function"""
        try:
            return 1.0 / (1.0 + math.exp(-x))
        except OverflowError:
            return 0.0 if x < 0 else 1.0
    
    def _sigmoid_derivative(self, output):
        """Derivative of sigmoid function"""
        return output * (1.0 - output)
    
    def save_weights(self, filename='kbann_weights.json'):
        """Save trained weights"""
        data = {
            'weights': dict(self.weights),
            'saved_at': datetime.now().isoformat(),
            'performance_metrics': self.performance_metrics
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_weights(self, filename='kbann_weights.json'):
        """Load trained weights"""
        with open(filename, 'r') as f:
            data = json.load(f)
        
        self.weights = defaultdict(float, data['weights'])
        self.performance_metrics = data.get('performance_metrics', {})
    
    def get_performance_report(self):
        """Generate performance report"""
        if not self.performance_metrics:
            return "No training data available"
        
        errors = list(self.performance_metrics.values())
        
        return {
            'total_epochs': len(self.performance_metrics),
            'initial_error': errors[0] if errors else 0,
            'final_error': errors[-1] if errors else 0,
            'improvement': (errors[0] - errors[-1]) if errors else 0,
            'improvement_percentage': ((errors[0] - errors[-1]) / errors[0] * 100) 
                                     if errors and errors[0] > 0 else 0
        }

class AdaptiveLearningSyste:
    """
    Adaptive learning system that improves diagnosis over time
    """
    
    def __init__(self):
        self.case_history = []
        self.pattern_database = defaultdict(int)
        self.accuracy_metrics = []
    
    def record_case(self, symptoms, diagnosis, confirmed=False):
        """Record a diagnosis case"""
        case = {
            'timestamp': datetime.now().isoformat(),
            'symptoms': symptoms,
            'diagnosis': diagnosis,
            'confirmed': confirmed
        }
        
        self.case_history.append(case)
        
        # Update pattern
        pattern_key = tuple(sorted(symptoms))
        self.pattern_database[pattern_key] += 1
    
    def get_pattern_frequency(self, symptoms):
        """Get frequency of symptom pattern"""
        pattern_key = tuple(sorted(symptoms))
        return self.pattern_database.get(pattern_key, 0)
    
    def calculate_accuracy(self, predicted, actual):
        """Calculate prediction accuracy"""
        accuracy = 1.0 if predicted == actual else 0.0
        self.accuracy_metrics.append(accuracy)
        return accuracy
    
    def get_average_accuracy(self):
        """Get average accuracy over time"""
        if not self.accuracy_metrics:
            return 0.0
        return sum(self.accuracy_metrics) / len(self.accuracy_metrics)
    
    def get_learning_statistics(self):
        """Get system learning statistics"""
        confirmed_cases = sum(1 for case in self.case_history if case['confirmed'])
        
        return {
            'total_cases': len(self.case_history),
            'confirmed_cases': confirmed_cases,
            'average_accuracy': self.get_average_accuracy(),
            'unique_patterns': len(self.pattern_database),
            'system_confidence': (confirmed_cases / len(self.case_history) * 100) 
                               if self.case_history else 0
        }
    
    def get_most_common_patterns(self, top_n=10):
        """Get most common symptom patterns"""
        sorted_patterns = sorted(
            self.pattern_database.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return [
            {
                'symptoms': list(pattern),
                'frequency': frequency
            }
            for pattern, frequency in sorted_patterns[:top_n]
        ]
    
    def export_learning_data(self, filename='learning_data.json'):
        """Export learning data for analysis"""
        data = {
            'case_history': self.case_history,
            'pattern_database': {
                str(k): v for k, v in self.pattern_database.items()
            },
            'statistics': self.get_learning_statistics(),
            'exported_at': datetime.now().isoformat()
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def import_learning_data(self, filename):
        """Import learning data"""
        with open(filename, 'r') as f:
            data = json.load(f)
        
        self.case_history = data.get('case_history', [])
        
        # Reconstruct pattern database
        for case in self.case_history:
            pattern_key = tuple(sorted(case['symptoms']))
            self.pattern_database[pattern_key] += 1
