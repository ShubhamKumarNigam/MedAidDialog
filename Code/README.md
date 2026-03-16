# Code

This folder contains the core implementation used for training and generating the MedAidDialog dataset and MedAidLM models.

---

## Files

### sft-MedAidDialog-llama.ipynb

The core training pipeline used for fine-tuning **Llama 3.2** on the MedAidDialog dataset.

Features include:

- Parameter-efficient fine-tuning (SFT)
- Memory-optimized training configuration
- Multi-turn dialogue formatting
- Per-disease diagnostic accuracy evaluation
- Performance monitoring and evaluation

The notebook demonstrates the complete training workflow used to produce the final MedAidLM models.

---

### Synthetic_groq_dialogs.py

A high-performance Python tool for generating large-scale synthetic medical dialogue datasets.

Key capabilities:

- Synthetic dialogue generation using **Llama 3.3 70B**
- Integration with the **Groq API**
- Realistic doctor–patient conversation simulation
- Progress tracking during dataset generation
- Robust error handling
- Session resume support for long-running jobs

This script enables scalable augmentation of medical dialogue datasets for training conversational medical models.

---

## Requirements

Typical dependencies include:

- Python 3.10+
- PyTorch
- Transformers
- PEFT
- datasets
- tqdm
