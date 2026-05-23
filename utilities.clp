;===============================================
; MEDICAL DIAGNOSIS SYSTEM - UTILITIES
;===============================================

;--- SYSTEM INITIALIZATION ---
(deffunction initialize-system ()
  (printout t crlf "=== Medical Diagnosis Expert System ===" crlf)
  (printout t "Initializing knowledge base..." crlf)
  (assert (system-status "initialized"))
  (assert (consultation-mode "active")))

(deffunction reset-patient-data ()
  (do-for-all-facts ((?f symptom)) TRUE
    (retract ?f))
  (do-for-all-facts ((?f diagnosis-result)) TRUE
    (retract ?f)))

;--- USER INPUT HANDLING ---
(deffunction get-symptom-severity ()
  (printout t "Enter severity (mild/moderate/severe): ")
  (return (read)))

(deffunction confirm-diagnosis (disease confidence severity)
  (printout t crlf "--- DIAGNOSIS RESULT ---" crlf)
  (printout t "Disease: " disease crlf)
  (printout t "Confidence: " confidence "%" crlf)
  (printout t "Severity: " severity crlf))

;--- CONFIDENCE CALCULATION ---
(deffunction calculate-confidence (?symptom-count ?total-symptoms)
  (if (eq ?total-symptoms 0)
    then (return 0)
    else (return (/ (* ?symptom-count 100) ?total-symptoms))))

;--- SEVERITY DETERMINATION ---
(deffunction determine-severity (?symptom-severity ?disease-risk)
  (if (and (eq ?symptom-severity "severe") (eq ?disease-risk "high"))
    then (return "critical")
    else (if (or (eq ?symptom-severity "severe") (eq ?disease-risk "high"))
      then (return "high")
      else (if (eq ?symptom-severity "moderate")
        then (return "medium")
        else (return "low")))))

;--- TREATMENT RECOMMENDATIONS ---
(deffunction get-recommendation (disease severity)
  (if (eq severity "critical")
    then (return "URGENT: Seek emergency medical care immediately!")
    else (if (eq severity "high")
      then (return "Contact healthcare provider as soon as possible")
      else (if (eq severity "medium")
        then (return "Schedule appointment with specialist")
        else (return "Monitor condition and maintain healthy lifestyle")))))

;--- RISK ASSESSMENT ---
(deffunction assess-risk (?age ?comorbidities ?symptoms-count)
  (bind ?risk-score 0)
  (if (or (>= ?age 60) (<= ?age 5))
    then (bind ?risk-score (+ ?risk-score 30)))
  (if (> ?comorbidities 0)
    then (bind ?risk-score (+ ?risk-score (* ?comorbidities 20))))
  (if (> ?symptoms-count 5)
    then (bind ?risk-score (+ ?risk-score 40)))
  
  (if (>= ?risk-score 70)
    then (return "high")
    else (if (>= ?risk-score 40)
      then (return "moderate")
      else (return "low"))))

;--- SYSTEM STATUS ---
(defrule system-ready
  (system-status "initialized")
  =>
  (printout t "Knowledge base loaded successfully!" crlf)
  (printout t "Ready for patient consultation." crlf crlf))

;--- SESSION MANAGEMENT ---
(deffunction start-new-consultation ()
  (reset-patient-data)
  (printout t crlf "=== NEW PATIENT CONSULTATION ===" crlf)
  (printout t "Clearing previous patient data..." crlf crlf))

(deffunction end-consultation ()
  (printout t crlf "=== CONSULTATION ENDED ===" crlf)
  (printout t "Thank you for using the Medical Diagnosis System." crlf)
  (printout t "Please consult a medical professional for confirmation." crlf))

;--- KNOWLEDGE BASE INTEGRITY CHECK ---
(deffunction verify-knowledge-base ()
  (bind ?disease-count 0)
  (do-for-all-facts ((?d disease)) TRUE
    (bind ?disease-count (+ ?disease-count 1)))
  (printout t "Knowledge Base Contains: " ?disease-count " diseases" crlf)
  (return ?disease-count))

;--- SESSION LOGGING ---
(deffunction log-diagnosis (disease confidence severity)
  (printout t "[LOG] Diagnosis: " disease " - Confidence: " confidence "% - Severity: " severity crlf))

;--- PATIENT HISTORY RETRIEVAL ---
(deffunction get-patient-history (patient-name)
  (bind ?found FALSE)
  (do-for-all-facts ((?p patient)) (eq ?p:name patient-name)
    (bind ?found TRUE)
    (printout t "Patient: " ?p:name crlf)
    (printout t "Age: " ?p:age crlf)
    (printout t "Gender: " ?p:gender crlf)
    (printout t "Medical History: " ?p:medical-history crlf))
  (return ?found))
