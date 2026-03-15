
📊 Dataset Architecture

1. MDDial Dataset (train.json, test.json)
Source: Official medical dialogue dataset consisting of expert-level doctor-patient interactions.
Role: Provides the "ground truth" for professional medical inquiry and natural patient behavior.

2. Synthetic Dialogues (synthetic_dialogs.json)
Generation: synthetic-dialogs-generated using Llama 3.3 70B via the Groq API.
Scale: Capable of generating thousands of unique clinical exchanges (e.g.,1101) to prevent overfitting and cover edge cases.
Augmentation: Focuses on expanding the variety of symptoms (118 categories) and disease-specific reasoning for the 12 target diseases.
 
