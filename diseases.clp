;===============================================
; MEDICAL DIAGNOSIS EXPERT SYSTEM - DISEASES KB
; 40 Common Diseases Knowledge Base
;===============================================

; ==== FACTS AND TEMPLATES ====
(deftemplate disease
  (slot name)
  (slot confidence (default 0))
  (slot severity (default "low"))
  (multislot symptoms)
  (multislot risk-factors)
  (slot treatment)
  (slot specialist))

(deftemplate symptom
  (slot name)
  (slot severity (default "mild")))

(deftemplate patient
  (slot name)
  (slot age)
  (slot gender)
  (multislot medical-history)
  (multislot current-medications))

(deftemplate diagnosis-result
  (slot disease)
  (slot confidence)
  (slot severity)
  (slot recommendation))

;===============================================
; DISEASE DATABASE: 40 DISEASES
;===============================================

;--- RESPIRATORY DISEASES ---
(assert (disease (name "Common Cold")
  (symptoms "cough" "runny nose" "sore throat" "sneezing" "fatigue")
  (risk-factors "cold weather" "weak immunity" "exposure to infected people")
  (treatment "rest, fluids, over-the-counter remedies")
  (specialist "general practitioner")))

(assert (disease (name "Influenza")
  (symptoms "high fever" "severe cough" "body aches" "headache" "fatigue" "chills")
  (risk-factors "seasonal" "weak immunity" "close contact")
  (treatment "antivirals, rest, fluids")
  (specialist "general practitioner")))

(assert (disease (name "Pneumonia")
  (symptoms "high fever" "chest pain" "severe cough" "difficulty breathing" "yellow sputum")
  (risk-factors "smoking" "weak immunity" "previous respiratory infection")
  (treatment "antibiotics, oxygen therapy")
  (specialist "pulmonologist")))

(assert (disease (name "Bronchitis")
  (symptoms "persistent cough" "mucus production" "fatigue" "shortness of breath")
  (risk-factors "smoking" "air pollution" "cold weather")
  (treatment "rest, expectorants, bronchodilators")
  (specialist "pulmonologist")))

(assert (disease (name "Asthma")
  (symptoms "wheezing" "shortness of breath" "chest tightness" "nighttime cough")
  (risk-factors "allergies" "family history" "air pollution")
  (treatment "inhalers, corticosteroids")
  (specialist "pulmonologist")))

(assert (disease (name "Tuberculosis")
  (symptoms "persistent cough" "chest pain" "hemoptysis" "night sweats" "weight loss")
  (risk-factors "close contact with infected" "weak immunity" "malnutrition")
  (treatment "anti-TB drugs therapy")
  (specialist "pulmonologist")))

;--- GASTROINTESTINAL DISEASES ---
(assert (disease (name "Gastroenteritis")
  (symptoms "diarrhea" "nausea" "vomiting" "abdominal cramps" "fever")
  (risk-factors "contaminated food" "viral infection" "poor hygiene")
  (treatment "rehydration, antiemetics")
  (specialist "gastroenterologist")))

(assert (disease (name "Peptic Ulcer Disease")
  (symptoms "epigastric pain" "nausea" "vomiting" "black stools" "loss of appetite")
  (risk-factors "H. pylori infection" "NSAIDs" "stress" "smoking")
  (treatment "proton pump inhibitors, H. pylori eradication")
  (specialist "gastroenterologist")))

(assert (disease (name "Irritable Bowel Syndrome")
  (symptoms "abdominal cramps" "diarrhea" "constipation" "bloating" "mucus in stool")
  (risk-factors "stress" "dietary factors" "hormonal changes")
  (treatment "dietary modifications, antispasmodics")
  (specialist "gastroenterologist")))

(assert (disease (name "Appendicitis")
  (symptoms "severe abdominal pain" "nausea" "vomiting" "fever" "loss of appetite")
  (risk-factors "male gender" "age 10-30" "family history")
  (treatment "emergency appendectomy")
  (specialist "surgeon")))

(assert (disease (name "Cholecystitis")
  (symptoms "right upper quadrant pain" "nausea" "vomiting" "fever" "bloating")
  (risk-factors "gallstones" "obesity" "high cholesterol" "female gender")
  (treatment "cholecystectomy, antibiotics")
  (specialist "surgeon")))

;--- CARDIOVASCULAR DISEASES ---
(assert (disease (name "Hypertension")
  (symptoms "headache" "shortness of breath" "nose bleeds" "dizziness")
  (risk-factors "obesity" "high sodium diet" "stress" "family history" "smoking")
  (treatment "antihypertensive medications, lifestyle changes")
  (specialist "cardiologist")))

(assert (disease (name "Coronary Artery Disease")
  (symptoms "chest pain" "shortness of breath" "fatigue" "irregular heartbeat")
  (risk-factors "smoking" "high cholesterol" "diabetes" "obesity" "sedentary lifestyle")
  (treatment "statins, antiplatelet drugs, angioplasty")
  (specialist "cardiologist")))

(assert (disease (name "Heart Failure")
  (symptoms "shortness of breath" "fatigue" "swollen ankles" "irregular heartbeat" "wheezing")
  (risk-factors "hypertension" "diabetes" "CAD" "previous MI")
  (treatment "ACE inhibitors, diuretics, beta-blockers")
  (specialist "cardiologist")))

(assert (disease (name "Atrial Fibrillation")
  (symptoms "irregular heartbeat" "palpitations" "shortness of breath" "dizziness" "fatigue")
  (risk-factors "hypertension" "heart disease" "thyroid disease" "obesity")
  (treatment "anticoagulants, rate control drugs")
  (specialist "cardiologist")))

(assert (disease (name "Myocardial Infarction")
  (symptoms "chest pain" "shortness of breath" "cold sweat" "nausea" "arm pain")
  (risk-factors "smoking" "high cholesterol" "diabetes" "stress" "family history")
  (treatment "thrombolytics, antiplatelet agents, angioplasty")
  (specialist "cardiologist")))

;--- ENDOCRINE DISEASES ---
(assert (disease (name "Type 2 Diabetes")
  (symptoms "increased thirst" "frequent urination" "fatigue" "blurred vision" "slow wound healing")
  (risk-factors "obesity" "sedentary lifestyle" "family history" "age over 45")
  (treatment "metformin, lifestyle modification, insulin")
  (specialist "endocrinologist")))

(assert (disease (name "Type 1 Diabetes")
  (symptoms "extreme thirst" "frequent urination" "fatigue" "irritability" "weight loss")
  (risk-factors "family history" "autoimmune condition" "viral infection")
  (treatment "insulin therapy, carbohydrate counting")
  (specialist "endocrinologist")))

(assert (disease (name "Hypothyroidism")
  (symptoms "fatigue" "weight gain" "cold intolerance" "dry skin" "hair loss")
  (risk-factors "age over 60" "female gender" "autoimmune disease")
  (treatment "levothyroxine replacement therapy")
  (specialist "endocrinologist")))

(assert (disease (name "Hyperthyroidism")
  (symptoms "weight loss" "heat intolerance" "palpitations" "anxiety" "tremor")
  (risk-factors "female gender" "stress" "autoimmune disease")
  (treatment "antithyroid drugs, beta-blockers, radioiodine")
  (specialist "endocrinologist")))

;--- INFECTIOUS DISEASES ---
(assert (disease (name "Malaria")
  (symptoms "high fever" "chills" "headache" "muscle pain" "sweating")
  (risk-factors "mosquito exposure" "tropical regions" "lack of prophylaxis")
  (treatment "artemisinin derivatives, antimalarial drugs")
  (specialist "infectious disease specialist")))

(assert (disease (name "Dengue Fever")
  (symptoms "high fever" "severe headache" "joint pain" "rash" "muscle pain")
  (risk-factors "mosquito exposure" "tropical climate" "previous dengue")
  (treatment "supportive care, fluid management")
  (specialist "infectious disease specialist")))

(assert (disease (name "COVID-19")
  (symptoms "fever" "cough" "loss of smell" "difficulty breathing" "fatigue")
  (risk-factors "viral exposure" "close contact" "weak immunity")
  (treatment "antivirals, supportive care, vaccination")
  (specialist "respiratory specialist")))

(assert (disease (name "Hepatitis B")
  (symptoms "jaundice" "abdominal pain" "nausea" "fatigue" "dark urine")
  (risk-factors "unprotected sex" "blood exposure" "contaminated needles")
  (treatment "antiviral therapy, supportive care")
  (specialist "hepatologist")))

(assert (disease (name "HIV/AIDS")
  (symptoms "fever" "fatigue" "rash" "night sweats" "weight loss")
  (risk-factors "unprotected sex" "blood exposure" "contaminated needles")
  (treatment "antiretroviral therapy")
  (specialist "infectious disease specialist")))

;--- NEUROLOGICAL DISEASES ---
(assert (disease (name "Migraine")
  (symptoms "severe headache" "nausea" "vomiting" "light sensitivity" "visual disturbances")
  (risk-factors "stress" "hormonal changes" "certain foods" "family history")
  (treatment "triptans, preventive medications")
  (specialist "neurologist")))

(assert (disease (name "Epilepsy")
  (symptoms "seizures" "loss of consciousness" "muscle twitching" "confusion")
  (risk-factors "brain injury" "family history" "high fever" "infections")
  (treatment "antiepileptic drugs, surgery")
  (specialist "neurologist")))

(assert (disease (name "Parkinson's Disease")
  (symptoms "tremor" "rigidity" "bradykinesia" "postural instability" "stiffness")
  (risk-factors "age over 60" "family history" "environmental toxins")
  (treatment "levodopa, dopamine agonists")
  (specialist "neurologist")))

(assert (disease (name "Alzheimer's Disease")
  (symptoms "memory loss" "confusion" "difficulty concentrating" "disorientation" "behavioral changes")
  (risk-factors "age over 65" "family history" "head injury" "cognitive decline")
  (treatment "cholinesterase inhibitors, memantine")
  (specialist "neurologist")))

(assert (disease (name "Stroke")
  (symptoms "sudden weakness" "facial drooping" "speech difficulty" "vision loss" "severe headache")
  (risk-factors "hypertension" "atrial fibrillation" "smoking" "diabetes")
  (treatment "thrombolytics, antiplatelet agents, rehabilitation")
  (specialist "neurologist")))

;--- MUSCULOSKELETAL DISEASES ---
(assert (disease (name "Osteoarthritis")
  (symptoms "joint pain" "stiffness" "limited range of motion" "swelling" "creaking")
  (risk-factors "age" "obesity" "previous injury" "repetitive strain")
  (treatment "NSAIDs, physical therapy, joint replacement")
  (specialist "orthopedist")))

(assert (disease (name "Rheumatoid Arthritis")
  (symptoms "joint pain" "swelling" "morning stiffness" "fatigue" "low-grade fever")
  (risk-factors "female gender" "family history" "smoking" "autoimmune")
  (treatment "DMARDs, biologics, NSAIDs")
  (specialist "rheumatologist")))

(assert (disease (name "Osteoporosis")
  (symptoms "bone pain" "loss of height" "stooped posture" "fractures" "back pain")
  (risk-factors "age" "female gender" "low calcium" "sedentary lifestyle")
  (treatment "calcium, vitamin D, bisphosphonates")
  (specialist "endocrinologist")))

(assert (disease (name "Gout")
  (symptoms "severe joint pain" "redness" "swelling" "warmth" "limited mobility")
  (risk-factors "high purine diet" "alcohol" "male gender" "obesity")
  (treatment "NSAIDs, colchicine, allopurinol")
  (specialist "rheumatologist")))

;--- DERMATOLOGICAL DISEASES ---
(assert (disease (name "Psoriasis")
  (symptoms "red patches" "white scales" "itching" "burning" "nail pitting")
  (risk-factors "family history" "stress" "infections" "cold weather")
  (treatment "topical steroids, systemic therapy")
  (specialist "dermatologist")))

(assert (disease (name "Eczema")
  (symptoms "itching" "redness" "dry skin" "cracked skin" "blistering")
  (risk-factors "family history" "allergies" "stress" "irritants")
  (treatment "emollients, topical steroids, antihistamines")
  (specialist "dermatologist")))

(assert (disease (name "Acne")
  (symptoms "pustules" "blackheads" "whiteheads" "oily skin" "inflammation")
  (risk-factors "hormonal changes" "genetics" "poor hygiene" "stress")
  (treatment "benzoyl peroxide, retinoids, antibiotics")
  (specialist "dermatologist")))

;--- MENTAL HEALTH DISEASES ---
(assert (disease (name "Depression")
  (symptoms "persistent sadness" "loss of interest" "fatigue" "sleep disturbance" "guilt")
  (risk-factors "stress" "trauma" "family history" "medical conditions")
  (treatment "antidepressants, psychotherapy")
  (specialist "psychiatrist")))

(assert (disease (name "Anxiety Disorder")
  (symptoms "excessive worry" "nervousness" "rapid heartbeat" "sweating" "trembling")
  (risk-factors "stress" "family history" "medical conditions" "caffeine")
  (treatment "SSRIs, benzodiazepines, therapy")
  (specialist "psychiatrist")))

;===============================================
; DIAGNOSTIC RULES
;===============================================

(defrule diagnose-common-cold
  (symptom (name "cough"))
  (symptom (name "runny nose"))
  (symptom (name "sore throat"))
  =>
  (assert (diagnosis-result (disease "Common Cold") (confidence 85) (severity "low")
    (recommendation "Rest, stay hydrated, use over-the-counter remedies. See doctor if symptoms persist beyond 2 weeks."))))

(defrule diagnose-influenza
  (symptom (name "high fever"))
  (symptom (name "severe cough"))
  (symptom (name "body aches"))
  (symptom (name "headache"))
  =>
  (assert (diagnosis-result (disease "Influenza") (confidence 90) (severity "medium")
    (recommendation "Take antivirals, rest, and fluids. Contact healthcare provider immediately."))))

(defrule diagnose-pneumonia
  (symptom (name "high fever"))
  (symptom (name "chest pain"))
  (symptom (name "severe cough"))
  (symptom (name "difficulty breathing"))
  =>
  (assert (diagnosis-result (disease "Pneumonia") (confidence 95) (severity "high")
    (recommendation "URGENT: Seek immediate medical attention. Requires antibiotics and possible hospitalization."))))

(defrule diagnose-asthma
  (symptom (name "wheezing"))
  (symptom (name "shortness of breath"))
  (symptom (name "chest tightness"))
  =>
  (assert (diagnosis-result (disease "Asthma") (confidence 88) (severity "medium")
    (recommendation "Use rescue inhaler. See pulmonologist for diagnosis and long-term management."))))

(defrule diagnose-hypertension
  (symptom (name "headache"))
  (symptom (name "dizziness"))
  =>
  (assert (diagnosis-result (disease "Hypertension") (confidence 70) (severity "medium")
    (recommendation "Monitor blood pressure regularly. Consult cardiologist for diagnosis and treatment."))))

(defrule diagnose-coronary-artery-disease
  (symptom (name "chest pain"))
  (symptom (name "shortness of breath"))
  =>
  (assert (diagnosis-result (disease "Coronary Artery Disease") (confidence 75) (severity "high")
    (recommendation "URGENT: Seek emergency care. Requires cardiac evaluation and stress testing."))))

(defrule diagnose-diabetes
  (symptom (name "increased thirst"))
  (symptom (name "frequent urination"))
  (symptom (name "fatigue"))
  =>
  (assert (diagnosis-result (disease "Type 2 Diabetes") (confidence 85) (severity "medium")
    (recommendation "Get blood glucose tests. See endocrinologist for diagnosis and management plan."))))

(defrule diagnose-gastroenteritis
  (symptom (name "diarrhea"))
  (symptom (name "vomiting"))
  (symptom (name "abdominal cramps"))
  =>
  (assert (diagnosis-result (disease "Gastroenteritis") (confidence 87) (severity "medium")
    (recommendation "Stay hydrated, avoid solid foods initially. Seek medical care if symptoms persist."))))

(defrule diagnose-stroke
  (symptom (name "sudden weakness"))
  (symptom (name "speech difficulty"))
  =>
  (assert (diagnosis-result (disease "Stroke") (confidence 98) (severity "critical")
    (recommendation "CRITICAL: Call emergency services immediately. This is a medical emergency."))))

(defrule diagnose-migraine
  (symptom (name "severe headache"))
  (symptom (name "nausea"))
  (symptom (name "light sensitivity"))
  =>
  (assert (diagnosis-result (disease "Migraine") (confidence 82) (severity "medium")
    (recommendation "Rest in dark room, take pain relievers. See neurologist if frequent."))))

(defrule diagnose-depression
  (symptom (name "persistent sadness"))
  (symptom (name "loss of interest"))
  (symptom (name "fatigue"))
  =>
  (assert (diagnosis-result (disease "Depression") (confidence 80) (severity "medium")
    (recommendation "Seek psychological evaluation and treatment. Consult psychiatrist immediately."))))

(defrule diagnose-anxiety
  (symptom (name "excessive worry"))
  (symptom (name "rapid heartbeat"))
  (symptom (name "sweating"))
  =>
  (assert (diagnosis-result (disease "Anxiety Disorder") (confidence 85) (severity "medium")
    (recommendation "Explore coping strategies and seek psychological support. Consult psychiatrist."))))
