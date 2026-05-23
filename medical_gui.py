#!/usr/bin/env python3
"""
Medical Diagnosis Expert System - GUI Interface
Interactive GUI for disease diagnosis based on symptoms

"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
from datetime import datetime
from python_gui.clips_interface import CLIPSInterface

class MedicalDiagnosisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Diagnosis Expert System")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")
        
        # Initialize CLIPS interface
        self.clips = CLIPSInterface()
        
        # Patient data
        self.patient_data = {
            'name': '',
            'age': '',
            'gender': '',
            'symptoms': [],
            'medical_history': [],
            'medications': []
        }
        
        self.selected_symptoms = []
        self.diagnosis_results = []
        
        # Create GUI
        self.create_widgets()
        self.load_symptoms()
        
    def create_widgets(self):
        """Create all GUI components"""
        
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame,
            text="🏥 Medical Diagnosis Expert System",
            font=("Helvetica", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=10)
        
        # Main container with notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create tabs
        self.patient_tab = ttk.Frame(self.notebook)
        self.symptoms_tab = ttk.Frame(self.notebook)
        self.diagnosis_tab = ttk.Frame(self.notebook)
        self.results_tab = ttk.Frame(self.notebook)
        self.history_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.patient_tab, text="Patient Info")
        self.notebook.add(self.symptoms_tab, text="Symptoms")
        self.notebook.add(self.diagnosis_tab, text="Diagnose")
        self.notebook.add(self.results_tab, text="Results")
        self.notebook.add(self.history_tab, text="History")
        
        # Build each tab
        self.build_patient_tab()
        self.build_symptoms_tab()
        self.build_diagnosis_tab()
        self.build_results_tab()
        self.build_history_tab()
        
        # Footer
        footer_frame = tk.Frame(self.root, bg="#ecf0f1", height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        footer_label = tk.Label(
            footer_frame,
            text="Disclaimer: This system is for educational purposes. Always consult a licensed medical professional.",
            font=("Helvetica", 8),
            bg="#ecf0f1",
            fg="#7f8c8d"
        )
        footer_label.pack(pady=10)
        
    def build_patient_tab(self):
        """Build patient information tab"""
        frame = ttk.Frame(self.patient_tab, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Patient Name
        ttk.Label(frame, text="Patient Name:", font=("Helvetica", 10, "bold")).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Age
        ttk.Label(frame, text="Age:", font=("Helvetica", 10, "bold")).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.age_entry = ttk.Entry(frame, width=30)
        self.age_entry.grid(row=1, column=1, pady=5, padx=10)
        
        # Gender
        ttk.Label(frame, text="Gender:", font=("Helvetica", 10, "bold")).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.gender_var = tk.StringVar(value="Not specified")
        gender_combo = ttk.Combobox(frame, textvariable=self.gender_var, 
                                     values=["Male", "Female", "Other", "Not specified"],
                                     width=28, state="readonly")
        gender_combo.grid(row=2, column=1, pady=5, padx=10)
        
        # Medical History
        ttk.Label(frame, text="Medical History:", font=("Helvetica", 10, "bold")).grid(row=3, column=0, sticky=tk.NW, pady=5)
        self.history_text = tk.Text(frame, height=5, width=40)
        self.history_text.grid(row=3, column=1, pady=5, padx=10, sticky=tk.EW)
        
        # Current Medications
        ttk.Label(frame, text="Current Medications:", font=("Helvetica", 10, "bold")).grid(row=4, column=0, sticky=tk.NW, pady=5)
        self.medications_text = tk.Text(frame, height=5, width=40)
        self.medications_text.grid(row=4, column=1, pady=5, padx=10, sticky=tk.EW)
        
        # Save patient button
        save_btn = ttk.Button(frame, text="Save Patient Info", command=self.save_patient_info)
        save_btn.grid(row=5, column=0, columnspan=2, pady=20)
        
        frame.columnconfigure(1, weight=1)
        
    def build_symptoms_tab(self):
        """Build symptoms selection tab - FIXED VERSION"""
        # Main frame
        main_frame = ttk.Frame(self.symptoms_tab, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Select Symptoms:", font=("Helvetica", 12, "bold"))
        title_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Listbox frame with scrollbar
        listbox_frame = ttk.Frame(main_frame)
        listbox_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.symptoms_listbox = tk.Listbox(
            listbox_frame, 
            selectmode=tk.MULTIPLE,
            yscrollcommand=scrollbar.set, 
            height=15,
            font=("Helvetica", 10)
        )
        self.symptoms_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.symptoms_listbox.yview)
        
        # Severity selection frame
        severity_frame = ttk.LabelFrame(main_frame, text="Symptom Severity", padding=10)
        severity_frame.pack(fill=tk.X, pady=10)
        
        self.severity_var = tk.StringVar(value="moderate")
        
        severity_label = ttk.Label(severity_frame, text="Select severity level:")
        severity_label.pack(anchor=tk.W)
        
        severity_options_frame = ttk.Frame(severity_frame)
        severity_options_frame.pack(fill=tk.X, pady=5)
        
        ttk.Radiobutton(severity_options_frame, text="Mild", 
                       variable=self.severity_var, value="mild").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(severity_options_frame, text="Moderate", 
                       variable=self.severity_var, value="moderate").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(severity_options_frame, text="Severe", 
                       variable=self.severity_var, value="severe").pack(side=tk.LEFT, padx=10)
        
        # ADD BUTTON - FIXED AND VISIBLE
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        add_btn = ttk.Button(
            button_frame, 
            text="Add Selected Symptoms", 
            command=self.add_symptoms,
            width=25
        )
        add_btn.pack()
        
        # Clear selection button
        clear_btn = ttk.Button(
            button_frame,
            text="Clear Selection",
            command=self.clear_symptom_selection,
            width=25
        )
        clear_btn.pack(pady=5)
        
        # Selected symptoms display
        selected_frame = ttk.LabelFrame(main_frame, text="Selected Symptoms for Diagnosis", padding=10)
        selected_frame.pack(fill=tk.X, pady=10)
        
        self.selected_symptoms_text = tk.Text(selected_frame, height=4, wrap=tk.WORD, font=("Helvetica", 9))
        self.selected_symptoms_text.pack(fill=tk.X)
        self.update_selected_symptoms_display()
        
    def build_diagnosis_tab(self):
        """Build diagnosis execution tab"""
        frame = ttk.Frame(self.diagnosis_tab, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Instructions
        instructions = tk.Text(frame, height=8, width=80, wrap=tk.WORD, bg="#f9f9f9")
        instructions.pack(pady=10, fill=tk.X)
        instructions.insert(tk.END, 
            "Instructions:\n"
            "1. Go to Patient Info tab and enter patient details\n"
            "2. Go to Symptoms tab and select all relevant symptoms\n"
            "3. Click 'Run Diagnosis' below\n"
            "4. View results in the Results tab\n\n"
            "Note: This system provides preliminary diagnosis suggestions only. "
            "Always consult a licensed medical professional for accurate diagnosis and treatment.")
        instructions.config(state=tk.DISABLED)
        
        # Diagnosis buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(pady=20)
        
        run_diagnosis_btn = ttk.Button(button_frame, text="Run Diagnosis", 
                                       command=self.run_diagnosis,
                                       width=20)
        run_diagnosis_btn.pack(side=tk.LEFT, padx=10)
        
        clear_btn = ttk.Button(button_frame, text="Clear All", 
                              command=self.clear_all,
                              width=20)
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # Status display
        ttk.Label(frame, text="Diagnosis Status:", font=("Helvetica", 10, "bold")).pack(anchor=tk.W, pady=(10, 0))
        self.status_text = tk.Text(frame, height=10, width=80)
        self.status_text.pack(pady=10, fill=tk.BOTH, expand=True)
        
    def build_results_tab(self):
        """Build results display tab"""
        frame = ttk.Frame(self.results_tab, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Diagnosis Results:", font=("Helvetica", 12, "bold")).pack(anchor=tk.W)
        
        # Results text
        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.results_text = tk.Text(frame, height=30, width=80, 
                                    yscrollcommand=scrollbar.set, wrap=tk.WORD)
        self.results_text.pack(fill=tk.BOTH, expand=True, pady=10)
        scrollbar.config(command=self.results_text.yview)
        
        # Export button
        export_btn = ttk.Button(frame, text="Export Results", command=self.export_results)
        export_btn.pack(pady=10)
        
    def build_history_tab(self):
        """Build consultation history tab"""
        frame = ttk.Frame(self.history_tab, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Consultation History:", font=("Helvetica", 12, "bold")).pack(anchor=tk.W)
        
        # History text
        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_display = tk.Text(frame, height=30, width=80,
                                       yscrollcommand=scrollbar.set, wrap=tk.WORD)
        self.history_display.pack(fill=tk.BOTH, expand=True, pady=10)
        scrollbar.config(command=self.history_display.yview)
        
        # Clear history button
        clear_history_btn = ttk.Button(frame, text="Clear History", command=self.clear_history)
        clear_history_btn.pack(pady=10)
        
    def load_symptoms(self):
        """Load symptoms from knowledge base"""
        symptoms = [
            # Respiratory
            "cough", "runny nose", "sore throat", "sneezing", "fatigue",
            "high fever", "severe cough", "body aches", "headache", "chills",
            "chest pain", "difficulty breathing", "yellow sputum",
            "shortness of breath", "wheezing", "chest tightness", "nighttime cough",
            "persistent cough", "mucus production", "hemoptysis", "night sweats",
            
            # Gastrointestinal
            "diarrhea", "nausea", "vomiting", "abdominal cramps",
            "fever", "epigastric pain", "black stools", "loss of appetite",
            "bloating", "mucus in stool", "constipation", "weight loss",
            "right upper quadrant pain",
            
            # Cardiovascular
            "palpitations", "irregular heartbeat", "cold sweat", "arm pain",
            "swollen ankles", "dizziness", "nose bleeds",
            
            # Endocrine
            "increased thirst", "frequent urination", "blurred vision",
            "slow wound healing", "weight gain",
            "cold intolerance", "dry skin", "hair loss",
            "heat intolerance", "anxiety", "tremor", "extreme thirst",
            "irritability",
            
            # Infectious
            "severe headache", "muscle pain", "sweating",
            "joint pain", "rash", "dark urine", "jaundice",
            "loss of smell",
            
            # Neurological
            "light sensitivity", "visual disturbances", "seizures",
            "loss of consciousness", "muscle twitching", "confusion",
            "rigidity", "bradykinesia", "postural instability",
            "stiffness", "memory loss", "difficulty concentrating",
            "disorientation", "behavioral changes",
            "sudden weakness", "facial drooping", "speech difficulty",
            "vision loss",
            
            # Musculoskeletal
            "joint pain", "limited range of motion", "swelling", "creaking",
            "morning stiffness", "low-grade fever", "loss of height",
            "stooped posture", "fractures", "back pain",
            "redness", "warmth", "bone pain",
            
            # Dermatological
            "itching", "red patches", "white scales", "burning",
            "nail pitting", "cracked skin", "blistering",
            "pustules", "blackheads", "whiteheads", "oily skin",
            "inflammation",
            
            # Mental Health
            "persistent sadness", "loss of interest", "sleep disturbance",
            "guilt", "excessive worry", "nervousness", "rapid heartbeat"
        ]
        
        # Remove duplicates and sort
        symptoms = sorted(list(set(symptoms)))
        
        for symptom in symptoms:
            self.symptoms_listbox.insert(tk.END, symptom)
            
    def save_patient_info(self):
        """Save patient information"""
        self.patient_data['name'] = self.name_entry.get()
        self.patient_data['age'] = self.age_entry.get()
        self.patient_data['gender'] = self.gender_var.get()
        self.patient_data['medical_history'] = self.history_text.get("1.0", tk.END).strip().split('\n')
        self.patient_data['medications'] = self.medications_text.get("1.0", tk.END).strip().split('\n')
        
        messagebox.showinfo("Success", "Patient information saved successfully!")
        
    def add_symptoms(self):
        """Add selected symptoms"""
        selected_indices = self.symptoms_listbox.curselection()
        
        if not selected_indices:
            messagebox.showwarning("Warning", "Please select at least one symptom!")
            return
            
        severity = self.severity_var.get()
        
        for idx in selected_indices:
            symptom = self.symptoms_listbox.get(idx)
            # Check if symptom already added
            symptom_names = [s[0] for s in self.selected_symptoms]
            if symptom not in symptom_names:
                self.selected_symptoms.append((symptom, severity))
        
        self.update_selected_symptoms_display()
        messagebox.showinfo("Success", f"Added {len(selected_indices)} symptom(s) with severity: {severity}")
        
    def clear_symptom_selection(self):
        """Clear all selected symptoms"""
        if messagebox.askyesno("Confirm", "Clear all selected symptoms?"):
            self.selected_symptoms = []
            self.symptoms_listbox.selection_clear(0, tk.END)
            self.update_selected_symptoms_display()
        
    def update_selected_symptoms_display(self):
        """Update display of selected symptoms"""
        self.selected_symptoms_text.delete("1.0", tk.END)
        
        if self.selected_symptoms:
            for symptom, severity in self.selected_symptoms:
                self.selected_symptoms_text.insert(tk.END, f"• {symptom} ({severity})\n")
        else:
            self.selected_symptoms_text.insert(tk.END, "No symptoms selected yet.\n\nSelect symptoms from the list above, choose severity, and click 'Add Selected Symptoms'.")
            
    def run_diagnosis(self):
        """Run diagnosis with CLIPS"""
        if not self.patient_data['name']:
            messagebox.showwarning("Warning", "Please enter patient name first!")
            self.notebook.select(0)  # Switch to Patient Info tab
            return
            
        if not self.selected_symptoms:
            messagebox.showwarning("Warning", "Please select at least one symptom!")
            self.notebook.select(1)  # Switch to Symptoms tab
            return
        
        self.status_text.delete("1.0", tk.END)
        self.status_text.insert(tk.END, "Running diagnosis...\n\n")
        self.root.update()
        
        try:
            # Pass patient data and symptoms to CLIPS
            results = self.clips.run_diagnosis(self.patient_data, self.selected_symptoms)
            
            self.diagnosis_results = results
            
            self.status_text.insert(tk.END, f"✓ Diagnosis completed successfully!\n")
            self.status_text.insert(tk.END, f"✓ Analyzed {len(self.selected_symptoms)} symptoms\n")
            self.status_text.insert(tk.END, f"✓ Found {len(results)} possible diagnoses\n\n")
            
            self.display_results(results)
            self.add_to_history()
            
            self.notebook.select(3)  # Switch to results tab
            
        except Exception as e:
            messagebox.showerror("Error", f"Diagnosis failed: {str(e)}")
            self.status_text.insert(tk.END, f"✗ Error: {str(e)}\n")
            
    def display_results(self, results):
        """Display diagnosis results"""
        self.results_text.delete("1.0", tk.END)
        
        self.results_text.insert(tk.END, f"{'='*80}\n")
        self.results_text.insert(tk.END, f"PATIENT: {self.patient_data['name']} | AGE: {self.patient_data['age']} | GENDER: {self.patient_data['gender']}\n")
        self.results_text.insert(tk.END, f"{'='*80}\n\n")
        
        self.results_text.insert(tk.END, f"SELECTED SYMPTOMS ({len(self.selected_symptoms)}):\n")
        for symptom, severity in self.selected_symptoms:
            self.results_text.insert(tk.END, f"  • {symptom} ({severity})\n")
        
        self.results_text.insert(tk.END, f"\n{'='*80}\n")
        self.results_text.insert(tk.END, f"DIAGNOSIS RESULTS:\n")
        self.results_text.insert(tk.END, f"{'='*80}\n\n")
        
        if results:
            for i, result in enumerate(results, 1):
                self.results_text.insert(tk.END, f"{i}. {result['disease']}\n")
                self.results_text.insert(tk.END, f"   Confidence: {result['confidence']}%\n")
                self.results_text.insert(tk.END, f"   Severity: {result['severity']}\n")
                self.results_text.insert(tk.END, f"   Recommendation: {result['recommendation']}\n")
                if 'symptoms_matched' in result:
                    self.results_text.insert(tk.END, f"   Matched Symptoms: {result['symptoms_matched']}\n")
                self.results_text.insert(tk.END, f"\n")
        else:
            self.results_text.insert(tk.END, "No definitive diagnosis found. Please consult a medical professional.\n")
        
        self.results_text.insert(tk.END, f"\n{'='*80}\n")
        self.results_text.insert(tk.END, "DISCLAIMER: This is preliminary diagnosis. Always consult a licensed medical professional.\n")
        
    def add_to_history(self):
        """Add current consultation to history"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history_entry = f"\n[{timestamp}]\nPatient: {self.patient_data['name']}\n"
        history_entry += f"Symptoms: {', '.join([s[0] for s in self.selected_symptoms])}\n"
        history_entry += f"Results: {', '.join([r['disease'] for r in self.diagnosis_results])}\n"
        
        self.history_display.insert(tk.END, history_entry + "\n" + "="*80 + "\n")
        
    def export_results(self):
        """Export results to file"""
        if not self.diagnosis_results:
            messagebox.showwarning("Warning", "No results to export!")
            return
        
        filename = f"diagnosis_{self.patient_data['name']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        try:
            with open(filename, 'w') as f:
                f.write(f"PATIENT: {self.patient_data['name']}\n")
                f.write(f"AGE: {self.patient_data['age']}\n")
                f.write(f"GENDER: {self.patient_data['gender']}\n\n")
                
                f.write("SYMPTOMS:\n")
                for symptom, severity in self.selected_symptoms:
                    f.write(f"  • {symptom} ({severity})\n")
                
                f.write("\n\nDIAGNOSIS RESULTS:\n")
                f.write("="*80 + "\n")
                for result in self.diagnosis_results:
                    f.write(f"\nDisease: {result['disease']}\n")
                    f.write(f"Confidence: {result['confidence']}%\n")
                    f.write(f"Severity: {result['severity']}\n")
                    f.write(f"Recommendation: {result['recommendation']}\n")
            
            messagebox.showinfo("Success", f"Results exported to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")
            
    def clear_all(self):
        """Clear all data for new consultation"""
        if messagebox.askyesno("Confirm", "Clear all data for new consultation?"):
            self.name_entry.delete(0, tk.END)
            self.age_entry.delete(0, tk.END)
            self.gender_var.set("Not specified")
            self.history_text.delete("1.0", tk.END)
            self.medications_text.delete("1.0", tk.END)
            self.symptoms_listbox.selection_clear(0, tk.END)
            self.selected_symptoms = []
            self.diagnosis_results = []
            self.status_text.delete("1.0", tk.END)
            self.results_text.delete("1.0", tk.END)
            self.update_selected_symptoms_display()
            
    def clear_history(self):
        """Clear consultation history"""
        if messagebox.askyesno("Confirm", "Clear all history?"):
            self.history_display.delete("1.0", tk.END)

def main():
    root = tk.Tk()
    app = MedicalDiagnosisGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()