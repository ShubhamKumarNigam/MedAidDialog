#!/usr/bin/env python3
"""
Bulk Medical Dialogue Generator using Groq API

Generates synthetic medical conversations using LLM API calls.
Optimized for bulk generation with progress tracking and resume capability.

Usage:
    # Generate 5000 dialogues:
    python bulk_groq_generator.py --api-key YOUR_API_KEY --num-dialogues 5000 --output new_5000_dialogues.json
    
    # Resume from a checkpoint:
    python bulk_groq_generator.py --api-key YOUR_API_KEY --resume --output new_5000_dialogues.json
"""

import argparse
import json
import logging
import os
import sys
import time
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List
import threading

# OpenAI client for Groq (OpenAI-compatible API)
from openai import OpenAI

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Thread-safe counters
progress_lock = threading.Lock()
completed_count = 0
error_count = 0


class ProgressTracker:
    """Track progress and estimate completion time."""
    
    def __init__(self, total, batch_size=10):
        self.total = total
        self.batch_size = batch_size
        self.start_time = None
        self.batch_times = []
        
    def start(self):
        self.start_time = datetime.now()
        
    def update(self, count=1):
        with progress_lock:
            global completed_count
            completed_count += count
            
    def update_error(self):
        with progress_lock:
            global error_count
            error_count += 1
    
    def get_progress(self):
        with progress_lock:
            return completed_count, error_count
    
    def estimate_remaining(self):
        with progress_lock:
            if completed_count <= 0:
                return None
            elapsed = (datetime.now() - self.start_time).total_seconds()
            rate = completed_count / elapsed
            remaining = (self.total - completed_count) / rate
            return remaining
    
    def print_status(self):
        completed, errors = self.get_progress()
        elapsed = (datetime.now() - self.start_time).total_seconds()
        remaining = self.estimate_remaining()
        
        if remaining:
            eta = str(timedelta(seconds=int(remaining)))
        else:
            eta = "Unknown"
        
        status = f"\rProgress: {completed}/{self.total} ({completed/self.total*100:.1f}%) | " \
                 f"Elapsed: {str(timedelta(seconds=int(elapsed)))} | " \
                 f"ETA: {eta} | Errors: {errors}"
        
        sys.stdout.write(status)
        sys.stdout.flush()


def create_groq_client(api_key: str) -> OpenAI:
    """Create a Groq client using OpenAI-compatible API."""
    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )


def load_patients(patients_path: str) -> list:
    """Load patient personas from YAML file."""
    import yaml
    
    with open(patients_path, 'r') as f:
        data = yaml.safe_load(f)
    
    return data.get('users', [])


def generate_single_dialogue_groq(client, patient, model_id: str, max_turns: int = 8, max_retries: int = 10) -> dict:
    """Generate a single medical dialogue using Groq API with rate limit handling."""
    
    # Add delay between requests to avoid rate limits
    time.sleep(0.5)  # Rate limiting delay
    
    # Symptom categories for variation
    symptoms = [
        "acid reflux", "stomach ache", "chest tightness", "cough", "nausea",
        "vomiting", "diarrhea", "bloating", "hiccup", "fever", "headache",
        "dizziness", "fatigue", "shortness of breath", "burning sensation behind the breastbone",
        "pain behind the breastbone", "pharynx discomfort", "expectoration", "hemoptysis"
    ]
    
    # Select random symptoms for this patient's complaint
    num_symptoms = random.randint(1, 3)
    patient_symptoms = random.sample(symptoms, min(num_symptoms, len(symptoms)))
    
    # Generate opening complaint
    opening_templates = [
        f"Hi Doctor, I am experiencing {', '.join(patient_symptoms[:-1])} and {patient_symptoms[-1]}",
        f"I have been feeling {', '.join(patient_symptoms[:-1])} and {patient_symptoms[-1]}",
        f"Recently, I am experiencing {', '.join(patient_symptoms[:-1])} and {patient_symptoms[-1]}",
        f"Doctor, I am having {', '.join(patient_symptoms[:-1])} and {patient_symptoms[-1]}",
        f"I am experiencing {', '.join(patient_symptoms)} for a while now",
    ]
    
    opening = random.choice(opening_templates)
    
    # Patient name for personalization
    patient_name = patient.get('name', 'Patient') if isinstance(patient, dict) else 'Patient'
    
    # Prompt for dialogue generation
    prompt = f"""Generate a realistic doctor-patient medical consultation dialogue.

Patient name: {patient_name}
Patient's initial complaint: "{opening}"

Generate a complete medical dialogue following this format:
- Patient asks about their symptoms in a natural way
- Doctor asks follow-up questions about other possible symptoms
- Doctor eventually provides a diagnosis (Esophagitis, Enteritis, or Gastritis)

Patient responses should be realistic - sometimes saying yes, sometimes no to questions about symptoms.

Respond with JSON in this exact format:
{{
    "opening_complaint": "{opening}",
    "exchanges": [
        {{"patient": "patient message 1", "doctor": "doctor question 1"}},
        {{"patient": "patient response 1", "doctor": "doctor question 2"}}
    ],
    "diagnosis": "final diagnosis from doctor"
}}

The dialogue should have 4-8 exchanges and sound natural. The doctor should ask about various symptoms. The patient should respond realistically. IMPORTANT: Do NOT include trailing commas in arrays or objects. Use valid JSON only."""

    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {"role": "system", "content": "You are a medical doctor conducting a patient consultation. Generate realistic, accurate medical dialogues in the exact JSON format requested. IMPORTANT: Do NOT include trailing commas in arrays or objects."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,  # Lower temperature for more consistent output
            max_tokens=2048,
            timeout=60
        )
        
        content = response.choices[0].message.content
        
        # Parse JSON from response with multiple fallback strategies
        try:
            # Try direct parse first
            result = json.loads(content)
        except json.JSONDecodeError:
            try:
                # Try removing trailing commas
                import re
                clean_content = re.sub(r',\s*([}\]])', r'\1', content)
                result = json.loads(clean_content)
            except json.JSONDecodeError:
                try:
                    # Try extracting from code blocks
                    if "```json" in content:
                        json_str = content.split("```json")[1].split("```")[0]
                    elif "```" in content:
                        json_str = content.split("```")[1].split("```")[0]
                    else:
                        json_str = content
                    
                    # Clean trailing commas
                    clean_content = re.sub(r',\s*([}\]])', r'\1', json_str)
                    result = json.loads(clean_content)
                except Exception as e2:
                    logger.error(f"Failed to parse JSON: {e2}")
                    return None
        
        # Convert to dialog format
        dialog = []
        
        # Add opening complaint
        if "opening_complaint" in result:
            dialog.append({
                "patient": result["opening_complaint"],
                "doctor": ""
            })
        
        # Add exchanges
        if "exchanges" in result:
            for exchange in result["exchanges"]:
                if "patient" in exchange and "doctor" in exchange:
                    # Update previous exchange's doctor message if empty
                    if dialog and not dialog[-1].get("doctor"):
                        dialog[-1]["doctor"] = exchange["doctor"]
                    
                    # Add patient response
                    dialog.append({
                        "patient": exchange["patient"],
                        "doctor": ""
                    })
        
        # Ensure last entry has diagnosis
        if dialog:
            diagnosis = result.get("diagnosis", "")
            if not dialog[-1].get("doctor"):
                dialog[-1]["doctor"] = diagnosis
            else:
                dialog.append({
                    "patient": "Thank you, Doctor.",
                    "doctor": diagnosis
                })
        
        return dialog if dialog else None
        
    except Exception as e:
        logger.error(f"Error generating dialogue: {e}")
        return None


def generate_dialogues_batch(client, patients, model_id: str, start_idx: int, 
                             batch_size: int, tracker: ProgressTracker) -> dict:
    """Generate a batch of dialogues."""
    
    batch_dialogues = {}
    
    # Select patients for this batch (cycle through if needed)
    batch_patients = []
    for i in range(batch_size):
        patient_idx = (start_idx + i) % len(patients)
        batch_patients.append(patients[patient_idx])
    
    for i, patient in enumerate(batch_patients):
        current_idx = start_idx + i + 1
        
        try:
            dialog = generate_single_dialogue_groq(client, patient, model_id)
            
            if dialog:
                key = f"Dialog {current_idx}"
                batch_dialogues[key] = dialog
                tracker.update(1)
            else:
                tracker.update_error()
                
        except Exception as e:
            logger.error(f"Error with patient: {e}")
            tracker.update_error()
    
    return batch_dialogues


def generate_all_dialogues(api_key: str, num_dialogues: int, output_path: str,
                           patients_path: str, model_id: str = "llama-3.3-70b-versatile",
                           batch_size: int = 10, resume: bool = False):
    """Generate all dialogues with progress tracking."""
    
    # Load patients
    logger.info(f"Loading patients from {patients_path}")
    patients = load_patients(patients_path)
    
    if not patients:
        logger.error("No patients found!")
        return
    
    logger.info(f"Loaded {len(patients)} patient personas")
    
    # Create Groq client
    client = create_groq_client(api_key)
    
    # Initialize tracker
    tracker = ProgressTracker(num_dialogues, batch_size)
    
    # Check for existing output (resume mode)
    existing_dialogues = {}
    start_idx = 0
    
    if resume and Path(output_path).exists():
        with open(output_path, 'r') as f:
            existing_dialogues = json.load(f)
        
        start_idx = len(existing_dialogues)
        logger.info(f"Resuming from dialogue {start_idx}")
    
    all_dialogues = existing_dialogues
    
    # Estimate time
    estimated_total_seconds = num_dialogues * 12  # ~12 seconds per dialogue
    estimated_time = str(timedelta(seconds=estimated_total_seconds))
    
    logger.info(f"\n{'='*60}")
    logger.info(f"Starting bulk dialogue generation using Groq API")
    logger.info(f"{'='*60}")
    logger.info(f"Total dialogues to generate: {num_dialogues}")
    logger.info(f"Batch size: {batch_size}")
    logger.info(f"Model: {model_id}")
    logger.info(f"Estimated time: ~{estimated_time}")
    logger.info(f"Output: {output_path}")
    logger.info(f"{'='*60}\n")
    
    tracker.start()
    
    # Generate in batches
    while start_idx < num_dialogues:
        current_batch_size = min(batch_size, num_dialogues - start_idx)
        
        # Generate batch
        batch_dialogues = generate_dialogues_batch(
            client, patients, model_id, start_idx, current_batch_size, tracker
        )
        
        # Add to all dialogues
        all_dialogues.update(batch_dialogues)
        
        # Save intermediate results every 50 dialogues
        if start_idx % 50 < batch_size:
            with open(output_path, 'w') as f:
                json.dump(all_dialogues, f, indent=2)
            logger.info(f"\nCheckpoint saved at dialogue {start_idx + current_batch_size}")
        
        # Print status
        tracker.print_status()
        
        # Update start index
        start_idx += current_batch_size
    
    # Final save
    with open(output_path, 'w') as f:
        json.dump(all_dialogues, f, indent=2)
    
    # Final status
    sys.stdout.write("\n")
    completed, errors = tracker.get_progress()
    elapsed = (datetime.now() - tracker.start_time).total_seconds()
    
    logger.info(f"\n{'='*60}")
    logger.info(f"GENERATION COMPLETE")
    logger.info(f"{'='*60}")
    logger.info(f"Total generated: {completed}")
    logger.info(f"Errors: {errors}")
    logger.info(f"Total time: {str(timedelta(seconds=int(elapsed)))}")
    logger.info(f"Output saved to: {output_path}")
    
    return all_dialogues


def main():
    parser = argparse.ArgumentParser(
        description="Bulk generate medical dialogues using Groq API"
    )
    
    parser.add_argument(
        "--api-key",
        type=str,
        default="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",
        help="Groq API key (or set via GROQ_API_KEY environment variable)"
    )
    parser.add_argument(
        "--num-dialogues", "-n",
        type=int,
        default=5000,
        help="Number of dialogues to generate (default: 5000)"
    )
    parser.add_argument(
        "--output-path", "-o",
        type=str,
        default="synthetic_5000_dialogues.json",
        help="Path to save generated dialogues"
    )
    parser.add_argument(
        "--patients-path",
        type=str,
        default="data/conversation_characters/medical_patients.yaml",
        help="Path to patient personas YAML file"
    )
    parser.add_argument(
        "--model-id",
        type=str,
        default="llama-3.3-70b-versatile",
        help="Model ID for Groq generation"
    )
    parser.add_argument(
        "--batch-size", "-b",
        type=int,
        default=10,
        help="Number of dialogues to process in each batch (default: 10)"
    )
    parser.add_argument(
        "--resume", "-r",
        action="store_true",
        help="Resume from existing output file"
    )
    
    args = parser.parse_args()
    
    # Get API key
    api_key = args.api_key or os.environ.get("GROQ_API_KEY")
    
    if not api_key:
        logger.error("No API key provided. Please set --api-key or GROQ_API_KEY environment variable.")
        sys.exit(1)
    
    # Resolve paths
    base_path = Path(__file__).parent
    
    try:
        dialogues = generate_all_dialogues(
            api_key=api_key,
            num_dialogues=args.num_dialogues,
            output_path=str(base_path / args.output_path),
            patients_path=str(base_path / args.patients_path),
            model_id=args.model_id,
            batch_size=args.batch_size,
            resume=args.resume
        )
        
        logger.info(f"\nSuccessfully generated {len(dialogues)} medical conversations!")
        
    except KeyboardInterrupt:
        logger.info("\n\nGeneration interrupted. Progress has been saved.")
        logger.info(f"Use --resume flag to continue from where you left off.")
        
    except Exception as e:
        logger.error(f"Error during generation: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

