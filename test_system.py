#!/usr/bin/env python3
"""
Test Script for Medical Diagnosis Expert System
Demonstrates all system components and capabilities
"""

import sys
from pathlib import Path
import json

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config import get_config_summary
from utils.kads import KADSFramework, ExpertSession
from utils.kbann import KBANNNetwork, AdaptiveLearningSyste
from python_gui.clips_interface import CLIPSInterface

def print_header(text):
    """Print section header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80)

def test_configuration():
    """Test system configuration"""
    print_header("TEST 1: System Configuration")
    
    config = get_config_summary()
    for key, value in config.items():
        print(f"  {key}: {value}")
    
    print("\n  ✓ Configuration loaded successfully")

def test_clips_interface():
    """Test CLIPS interface"""
    print_header("TEST 2: CLIPS Interface")
    
    clips = CLIPSInterface()
    
    # Test patient data
    patient = {
        'name': 'Test Patient',
        'age': 35,
        'gender': 'Male',
        'medical_history': ['hypertension'],
        'medications': ['lisinopril']
    }
    
    # Test symptoms
    symptoms = [
        ('high fever', 'severe'),
        ('severe cough', 'severe'),
        ('body aches', 'moderate'),
        ('headache', 'moderate')
    ]
    
    print(f"  Patient: {patient['name']}, Age: {patient['age']}")
    print(f"  Symptoms: {[s[0] for s in symptoms]}")
    
    # Run diagnosis
    results = clips.run_diagnosis(patient, symptoms)
    
    print(f"\n  Diagnosis Results ({len(results)} found):")
    for i, result in enumerate(results[:3], 1):
        print(f"    {i}. {result['disease']}")
        print(f"       Confidence: {result['confidence']}%")
        print(f"       Severity: {result['severity']}")
        print(f"       Recommendation: {result['recommendation'][:60]}...")
    
    print("\n  ✓ CLIPS interface working correctly")

def test_kads_framework():
    """Test KADS framework"""
    print_header("TEST 3: KADS Framework")
    
    kads = KADSFramework()
    
    # Create task model
    print("  Creating task model...")
    task = kads.create_task_model("Medical Diagnosis", "Diagnose diseases from symptoms")
    print(f"    ✓ Task: {task['task_name']}")
    
    # Create domain model
    print("\n  Creating domain model...")
    domain = kads.create_domain_model("Medical")
    print(f"    ✓ Domain: {domain['domain_name']}")
    print(f"    ✓ Inference types: {len(domain['inference_types'])}")
    
    # Create inference model
    print("\n  Creating inference model...")
    inference = kads.create_inference_model()
    print(f"    ✓ Inference types defined: {len(inference['inference_types'])}")
    for inf_type in inference['inference_types']:
        print(f"      - {inf_type}")
    
    # Document knowledge
    print("\n  Documenting medical knowledge...")
    knowledge = kads.document_medical_knowledge("Influenza", {
        'symptoms': ['high fever', 'severe cough', 'body aches'],
        'tests': ['rapid test', 'PCR test'],
        'risk_factors': ['close contact', 'weak immunity'],
        'treatments': ['antivirals', 'rest', 'fluids'],
        'prognosis': 'Usually recovers in 7-14 days',
        'specialist': 'Infectious disease specialist',
        'reliability': 95
    })
    print(f"    ✓ Documented: {knowledge['disease']}")
    print(f"    ✓ Reliability: {knowledge['reliability_score']}%")
    
    # Validate knowledge
    print("\n  Validating knowledge...")
    is_valid, validation = kads.validate_knowledge("Influenza")
    print(f"    ✓ Valid: {is_valid}")
    print(f"    ✓ Has symptoms: {validation['has_symptoms']}")
    print(f"    ✓ Has tests: {validation['has_tests']}")
    print(f"    ✓ Has treatments: {validation['has_treatments']}")
    
    # Expert session
    print("\n  Creating expert session...")
    expert = ExpertSession("Dr. Smith", "Infectious Diseases")
    expert.add_knowledge_point("Influenza presents with sudden onset fever")
    expert.add_knowledge_point("Body aches are prominent in influenza")
    expert.verify_knowledge(0)
    
    report = expert.get_session_report()
    print(f"    ✓ Expert: {report['expert']}")
    print(f"    ✓ Knowledge points: {report['knowledge_points_acquired']}")
    print(f"    ✓ Verified: {report['knowledge_points_verified']}")
    print(f"    ✓ Completion: {report['completion_percentage']:.1f}%")
    
    print("\n  ✓ KADS framework working correctly")

def test_kbann_network():
    """Test KBANN neural network"""
    print_header("TEST 4: KBANN Neural Network")
    
    # Initialize network
    diseases = ['Common Cold', 'Influenza', 'Pneumonia', 'Bronchitis', 'Asthma']
    network = KBANNNetwork()
    network.initialize_network(diseases)
    
    print(f"  Network initialized with {len(diseases)} diseases")
    print(f"  Output layer size: {len(network.output_layer)}")
    
    # Create sample training data
    print("\n  Creating training samples...")
    training_samples = [
        {
            'symptoms': ['cough', 'runny nose', 'sore throat'],
            'diagnosis': 'Common Cold'
        },
        {
            'symptoms': ['high fever', 'severe cough', 'body aches'],
            'diagnosis': 'Influenza'
        },
        {
            'symptoms': ['high fever', 'chest pain', 'severe cough'],
            'diagnosis': 'Pneumonia'
        },
        {
            'symptoms': ['persistent cough', 'mucus production'],
            'diagnosis': 'Bronchitis'
        },
        {
            'symptoms': ['wheezing', 'shortness of breath'],
            'diagnosis': 'Asthma'
        }
    ]
    
    print(f"    ✓ Created {len(training_samples)} training samples")
    
    # Train network
    print("\n  Training network (this may take a moment)...")
    network.train(training_samples, epochs=50)
    print("    ✓ Training completed")
    
    # Get performance
    perf = network.get_performance_report()
    print(f"\n  Performance Report:")
    print(f"    Initial error: {perf['initial_error']:.4f}")
    print(f"    Final error: {perf['final_error']:.4f}")
    print(f"    Improvement: {perf['improvement_percentage']:.2f}%")
    
    # Make predictions
    print("\n  Making predictions...")
    test_symptoms = ['high fever', 'severe cough', 'body aches']
    predictions = network.predict(test_symptoms)
    print(f"    Symptoms: {test_symptoms}")
    print(f"    Top 3 predictions:")
    for disease, confidence in predictions[:3]:
        print(f"      - {disease}: {confidence*100:.1f}%")
    
    print("\n  ✓ KBANN network working correctly")

def test_adaptive_learning():
    """Test adaptive learning system"""
    print_header("TEST 5: Adaptive Learning System")
    
    learning = AdaptiveLearningSyste()
    
    # Record some cases
    print("  Recording patient cases...")
    
    cases = [
        (['high fever', 'cough'], 'Influenza', True),
        (['fever', 'cough'], 'Common Cold', True),
        (['high fever', 'cough', 'chest pain'], 'Pneumonia', True),
        (['persistent cough', 'mucus'], 'Bronchitis', True),
        (['wheezing', 'shortness of breath'], 'Asthma', True),
    ]
    
    for symptoms, diagnosis, confirmed in cases:
        learning.record_case(symptoms, diagnosis, confirmed)
    
    print(f"    ✓ Recorded {len(cases)} cases")
    
    # Get statistics
    print("\n  Learning Statistics:")
    stats = learning.get_learning_statistics()
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"    {key}: {value:.2f}")
        else:
            print(f"    {key}: {value}")
    
    # Get patterns
    print("\n  Top symptom patterns:")
    patterns = learning.get_most_common_patterns(top_n=3)
    for i, pattern in enumerate(patterns, 1):
        print(f"    {i}. {pattern['symptoms']} (frequency: {pattern['frequency']})")
    
    print("\n  ✓ Adaptive learning system working correctly")

def test_data_export():
    """Test data export capabilities"""
    print_header("TEST 6: Data Export/Import")
    
    # Test KADS export
    print("  Testing KADS export...")
    kads = KADSFramework()
    kads.document_medical_knowledge("Test Disease", {
        'symptoms': ['test symptom'],
        'tests': ['test'],
        'risk_factors': ['factor'],
        'treatments': ['treatment'],
        'specialist': 'specialist'
    })
    
    export_file = 'test_kads_export.json'
    kads.export_knowledge_base(export_file)
    print(f"    ✓ Exported to {export_file}")
    
    # Test KBANN export
    print("\n  Testing KBANN export...")
    network = KBANNNetwork()
    network.initialize_network(['Disease1', 'Disease2'])
    model_file = 'test_kbann_model.json'
    network.save_weights(model_file)
    print(f"    ✓ Exported to {model_file}")
    
    # Test adaptive learning export
    print("\n  Testing Adaptive Learning export...")
    learning = AdaptiveLearningSyste()
    learning.record_case(['symptom1', 'symptom2'], 'Disease1', True)
    learn_file = 'test_learning_data.json'
    learning.export_learning_data(learn_file)
    print(f"    ✓ Exported to {learn_file}")
    
    print("\n  ✓ Data export working correctly")

def run_all_tests():
    """Run all tests"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*78 + "║")
    print("║" + "  Medical Diagnosis Expert System - Comprehensive Test Suite".center(78) + "║")
    print("║" + " "*78 + "║")
    print("╚" + "="*78 + "╝")
    
    try:
        test_configuration()
        test_clips_interface()
        test_kads_framework()
        test_kbann_network()
        test_adaptive_learning()
        test_data_export()
        
        print_header("ALL TESTS COMPLETED SUCCESSFULLY ✓")
        print("\n  The Medical Diagnosis Expert System is ready to use!")
        print("\n  To launch the GUI, run: python main.py\n")
        
    except Exception as e:
        print_header("ERROR DURING TESTING")
        print(f"\n  Error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
