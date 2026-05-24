# MedAidDialog: A Multilingual Multi-Turn Medical Dialogue Dataset for Accessible Healthcare (MeLLM@ACL2026)

<img width="827" height="612" alt="Screenshot 2026-05-24 at 6 27 31 PM" src="https://github.com/user-attachments/assets/a7d1522f-ec09-4b43-9ddc-c34f69467532" />


  <p align="center">
  <a href="https://github.com/ShubhamKumarNigam/IndicMedDialog"><b>[🌐 GitHub]</b></a> •
  <a href="https://arxiv.org/abs/2605.13292v1"><b>[📄 ArXiv]</b></a> •
  <a href="HuggingFace Models/Results Link"><b>[🤗 HF Results]</b></a> •
  <a href="HuggingFace Dataset Link"><b>[🤗 HF Dataset]</b></a>
</p>

Conversational artificial intelligence has the potential to assist users in preliminary medical consultations, particularly in settings where access to healthcare professionals is limited. However, many existing medical dialogue systems operate in a single-turn question--answering paradigm or rely on template-based datasets, limiting conversational realism and multilingual applicability. In this work, we introduce **MedAidDialog**, a multilingual multi-turn medical dialogue dataset designed to simulate realistic physician--patient consultations. The dataset extends the **MDDial** corpus by generating synthetic consultations using large language models and further expands them into a parallel multilingual corpus covering seven languages: English, Hindi, Telugu, Tamil, Bengali, Marathi, and Arabic. 
 
Building on this dataset, we develop **MedAidLM**, a conversational medical model trained using parameter-efficient fine-tuning on quantized small language models, enabling deployment without high-end computational infrastructure. Our framework additionally incorporates optional patient pre-context information (e.g., age, gender, allergies) to personalize the consultation process. Experimental results demonstrate that the proposed system can effectively perform symptom elicitation through multi-turn dialogue and generate diagnostic recommendations. We further conduct medical expert evaluation to assess the plausibility and coherence of the generated consultations. 

---

## Disclaimer

This system is intended for **research purposes only**.  
It is **not a replacement for professional medical advice**.

Users should always **consult a qualified medical professional** for diagnosis and treatment decisions.
