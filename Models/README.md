# Models

This directory contains the fine-tuned model checkpoints for MedAidLM.

Due to the large size of the models, they are hosted externally.

---

## Download Models

All trained models can be accessed here:

https://drive.google.com/drive/folders/1FAudlZt8JZ0mrLdg8RQJVq8kEBODEmgL?usp=sharing

---

## Available Models

The following model families were fine-tuned on the MedAidDialog dataset:

### Llama

Fine-tuned versions of **Llama 3.2 models** trained on the MedAidDialog corpus.

These models achieved the **best performance in our experiments**.

---

### Mistral

Fine-tuned **Mistral 7B Instruct models** trained using supervised fine-tuning on the combined dataset.

---

### Qwen

Fine-tuned **Qwen models** adapted for conversational medical dialogue generation.

---

### DeepSeek

Fine-tuned **DeepSeek distilled models** used for compact inference experiments.

---

## Model Usage

These models are designed for:

- Multi-turn medical dialogue
- Symptom elicitation
- Disease prediction

They can be loaded using the HuggingFace Transformers library.

---

## Disclaimer

These models are **research prototypes** and should not be used as a replacement for professional medical diagnosis.
