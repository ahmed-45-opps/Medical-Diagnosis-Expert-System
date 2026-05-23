"""
Configuration Settings for Medical Diagnosis Expert System
"""

from pathlib import Path
from datetime import datetime

# ============================================================================
# PROJECT PATHS
# ============================================================================
PROJECT_ROOT = Path(__file__).parent
CLIPS_KB_PATH = PROJECT_ROOT / "clips_kb"
PYTHON_GUI_PATH = PROJECT_ROOT / "python_gui"
UTILS_PATH = PROJECT_ROOT / "utils"
DATA_PATH = PROJECT_ROOT / "data"
MODELS_PATH = PROJECT_ROOT / "models"

# Create directories if they don't exist
CLIPS_KB_PATH.mkdir(exist_ok=True)
DATA_PATH.mkdir(exist_ok=True)
MODELS_PATH.mkdir(exist_ok=True)

# ============================================================================
# CLIPS CONFIGURATION
# ============================================================================
CLIPS_EXECUTABLE = "/usr/bin/clips"  # Path to CLIPS executable
CLIPS_TIMEOUT = 10  # Seconds
DISEASES_KB_FILE = CLIPS_KB_PATH / "diseases.clp"
UTILITIES_KB_FILE = CLIPS_KB_PATH / "utilities.clp"

# ============================================================================
# DIAGNOSIS ENGINE SETTINGS
# ============================================================================
# Minimum confidence threshold for diagnosis
MIN_CONFIDENCE_THRESHOLD = 40  # Percentage (0-100)

# Maximum number of diagnoses to display
MAX_DIAGNOSIS_RESULTS = 5

# Confidence ranges
CONFIDENCE_RANGES = {
    'low': (0, 40),
    'medium': (40, 70),
    'high': (70, 90),
    'very_high': (90, 100)
}

# Severity levels
SEVERITY_LEVELS = {
    'low': 1,
    'medium': 2,
    'high': 3,
    'critical': 4
}

# ============================================================================
# KADS SETTINGS
# ============================================================================
# Knowledge Acquisition and Documentation Structuring
KADS_KNOWLEDGE_FILE = DATA_PATH / "knowledge_base.json"
KADS_EXPORT_FORMAT = "json"  # json or xml
EXPERT_SESSION_TIMEOUT = 3600  # Seconds

# ============================================================================
# KBANN SETTINGS
# ============================================================================
# Knowledge-Based Artificial Neural Network
KBANN_MODEL_FILE = MODELS_PATH / "kbann_model.json"
KBANN_WEIGHTS_FILE = MODELS_PATH / "kbann_weights.json"

# Neural Network Parameters
LEARNING_RATE = 0.01  # Learning rate for backpropagation
TRAINING_EPOCHS = 100  # Number of training iterations
HIDDEN_LAYER_SIZE = 40  # Number of hidden neurons (one per disease)
ACTIVATION_FUNCTION = 'sigmoid'  # 'sigmoid', 'tanh', 'relu'

# Momentum for training
MOMENTUM = 0.9

# Weight initialization
WEIGHT_INIT_RANGE = (-0.5, 0.5)

# ============================================================================
# ADAPTIVE LEARNING SETTINGS
# ============================================================================
LEARNING_DATA_FILE = DATA_PATH / "learning_data.json"
CASE_HISTORY_FILE = DATA_PATH / "case_history.json"
PATTERN_DATABASE_FILE = DATA_PATH / "patterns.json"

# Learning parameters
CASE_CONFIRMATION_WEIGHT = 1.0  # Weight of confirmed cases
UNCONFIRMED_CASE_WEIGHT = 0.5   # Weight of unconfirmed cases

# ============================================================================
# PATIENT DATA SETTINGS
# ============================================================================
PATIENT_DATABASE_FILE = DATA_PATH / "patients.json"
CONSULTATION_HISTORY_FILE = DATA_PATH / "consultations.json"

# Patient data retention
KEEP_PATIENT_HISTORY = True
PATIENT_HISTORY_DAYS = 365 * 5  # 5 years

# ============================================================================
# GUI SETTINGS
# ============================================================================
# Window size
GUI_WINDOW_WIDTH = 1200
GUI_WINDOW_HEIGHT = 800

# Theme colors
GUI_COLORS = {
    'primary': '#2c3e50',      # Dark blue-gray
    'secondary': '#3498db',    # Light blue
    'success': '#27ae60',      # Green
    'warning': '#f39c12',      # Orange
    'danger': '#e74c3c',       # Red
    'light': '#ecf0f1',        # Light gray
    'text': '#2c3e50'          # Text color
}

# Font settings
GUI_FONTS = {
    'header': ('Helvetica', 20, 'bold'),
    'title': ('Helvetica', 14, 'bold'),
    'normal': ('Helvetica', 10),
    'small': ('Helvetica', 8)
}

# ============================================================================
# EXPORT SETTINGS
# ============================================================================
EXPORT_DIRECTORY = DATA_PATH / "exports"
EXPORT_DIRECTORY.mkdir(exist_ok=True)

EXPORT_FORMAT = "txt"  # txt, pdf, csv, json
EXPORT_TIMESTAMP = True  # Include timestamp in filename

# ============================================================================
# LOGGING SETTINGS
# ============================================================================
LOG_FILE = DATA_PATH / f"system_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL

LOG_FORMAT = {
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'date_format': '%Y-%m-%d %H:%M:%S'
}

# ============================================================================
# SYSTEM INFORMATION
# ============================================================================
SYSTEM_NAME = "Medical Diagnosis Expert System"
SYSTEM_VERSION = "1.0.0"
SYSTEM_AUTHOR = "Expert Systems Team"

# Number of diseases in knowledge base
TOTAL_DISEASES = 40

# Diagnostic modes
DIAGNOSTIC_MODES = {
    'quick': {
        'description': 'Quick diagnosis with minimum symptoms',
        'min_symptoms': 1,
        'analysis_depth': 'basic'
    },
    'standard': {
        'description': 'Standard diagnosis with moderate analysis',
        'min_symptoms': 3,
        'analysis_depth': 'moderate'
    },
    'comprehensive': {
        'description': 'Comprehensive diagnosis with full analysis',
        'min_symptoms': 5,
        'analysis_depth': 'deep'
    }
}

# ============================================================================
# DATABASE SETTINGS (For future enhancement)
# ============================================================================
DATABASE_TYPE = "json"  # json, sqlite, postgresql
DATABASE_FILE = DATA_PATH / "medical_system.db"

# Connection settings (for database systems)
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "admin"
DB_PASSWORD = ""
DB_NAME = "medical_diagnosis"

# ============================================================================
# API SETTINGS (For future web service)
# ============================================================================
API_ENABLED = False
API_HOST = "127.0.0.1"
API_PORT = 5000
API_DEBUG = True

# ============================================================================
# SECURITY SETTINGS
# ============================================================================
ENABLE_PATIENT_PRIVACY = True
ENCRYPT_PATIENT_DATA = False
ANONYMIZE_EXPORTS = False

# ============================================================================
# PERFORMANCE SETTINGS
# ============================================================================
# Cache settings
ENABLE_CACHING = True
CACHE_EXPIRY_HOURS = 24

# Diagnosis timing
DIAGNOSIS_TIMEOUT = 30  # Seconds
BATCH_PROCESSING = False
BATCH_SIZE = 10

# ============================================================================
# VALIDATION SETTINGS
# ============================================================================
# Input validation
VALIDATE_PATIENT_AGE = True
AGE_MIN = 0
AGE_MAX = 150

VALIDATE_SYMPTOM_COUNT = True
SYMPTOM_MIN = 1
SYMPTOM_MAX = 50

# ============================================================================
# NOTIFICATION SETTINGS
# ============================================================================
ENABLE_NOTIFICATIONS = True
CRITICAL_SEVERITY_ALERT = True
CRITICAL_DISEASES = [
    'Stroke',
    'Myocardial Infarction',
    'Acute Appendicitis',
    'Pneumonia',
    'Severe Sepsis'
]

# ============================================================================
# DEBUG SETTINGS
# ============================================================================
DEBUG_MODE = False
VERBOSE_OUTPUT = False
SHOW_INFERENCE_TRACE = False
SAVE_DEBUG_LOG = True

# ============================================================================
# DISCLAIMER MESSAGE
# ============================================================================
DISCLAIMER_MESSAGE = """
MEDICAL DIAGNOSIS DISCLAIMER

This Medical Diagnosis Expert System is developed for EDUCATIONAL and RESEARCH purposes only.

IMPORTANT - PLEASE READ:
- This system is NOT intended to replace professional medical diagnosis
- Results should NOT be used as the sole basis for medical decisions
- Always consult a qualified and licensed medical professional for:
  * Accurate diagnosis
  * Proper medical treatment
  * Prescription medications
  * Emergency situations
  
LIMITATIONS:
- The system has accuracy limitations based on available information
- Not all diseases and symptoms are included
- Clinical judgment by healthcare professionals is essential
- Emergency medical situations require immediate professional care

LIABILITY:
- Users assume all responsibility for the use of this system
- The developers are not liable for any medical decisions made based on this system

By using this system, you acknowledge that you understand and agree to these terms.
"""

# ============================================================================
# HELPER FUNCTION
# ============================================================================
def get_config_summary():
    """Get a summary of current configuration"""
    return {
        'project_root': str(PROJECT_ROOT),
        'system_name': SYSTEM_NAME,
        'system_version': SYSTEM_VERSION,
        'total_diseases': TOTAL_DISEASES,
        'min_confidence': MIN_CONFIDENCE_THRESHOLD,
        'max_results': MAX_DIAGNOSIS_RESULTS,
        'learning_rate': LEARNING_RATE,
        'training_epochs': TRAINING_EPOCHS,
        'debug_mode': DEBUG_MODE
    }
