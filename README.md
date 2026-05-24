# MedAidDialog: A Multilingual Multi-Turn Medical Dialogue Dataset for Accessible Healthcare (MeLLM@ACL2026)

<img width="1200" height="830" alt="Screenshot 2026-05-24 at 6 27 31 PM" src="https://github.com/user-attachments/assets/a7d1522f-ec09-4b43-9ddc-c34f69467532" />


  <p align="center">
  <a href="https://github.com/ShubhamKumarNigam/MedAidDialog"><b>[🌐 GitHub]</b></a> •
  <a href="https://arxiv.org/pdf/2603.24132"><b>[📄 ArXiv]</b></a> •
  <a href="HuggingFace Models/Results Link"><b>[🤗 HF Results]</b></a> •
  <a href="HuggingFace Dataset Link"><b>[🤗 HF Dataset]</b></a>
</p>

<p align="center">
  <a href="https://sites.google.com/view/shubhamkumarnigam">Shubham Kumar Nigam</a>, <a href="https://www.linkedin.com/in/suparnojit/">Suparnojit Sarkar</a>,and <a href="https://www.linkedin.com/in/piyush-patel-751b2a368/">Piyush Patel</a>
</p>
<p align="center">
  <b>[MedAidDialog: A Multilingual Multi-Turn Medical Dialogue Dataset for Accessible Healthcare]</b> <a href="https://www.aclweb.org/aclwiki/BioNLP_Workshop"> <b>(MeLLM@<a href=https://2026.aclweb.org/">ACL2026)</b>
</p>

Conversational artificial intelligence has the potential to assist users in preliminary medical consultations, particularly in settings where access to healthcare professionals is limited. However, many existing medical dialogue systems operate in a single-turn question--answering paradigm or rely on template-based datasets, limiting conversational realism and multilingual applicability. In this work, we introduce **MedAidDialog**, a multilingual multi-turn medical dialogue dataset designed to simulate realistic physician--patient consultations. The dataset extends the **MDDial** corpus by generating synthetic consultations using large language models and further expands them into a parallel multilingual corpus covering seven languages: English, Hindi, Telugu, Tamil, Bengali, Marathi, and Arabic. 
 
Building on this dataset, we develop **MedAidLM**, a conversational medical model trained using parameter-efficient fine-tuning on quantized small language models, enabling deployment without high-end computational infrastructure. Our framework additionally incorporates optional patient pre-context information (e.g., age, gender, allergies) to personalize the consultation process. Experimental results demonstrate that the proposed system can effectively perform symptom elicitation through multi-turn dialogue and generate diagnostic recommendations. We further conduct medical expert evaluation to assess the plausibility and coherence of the generated consultations. 

---


If you have any questions about this work, please email the authors at:

```text
shubhamkumarnigam@gmail.com, suparnojitsarkar@gmail.com, ppiyush0005@gmail.com
```

---

## Citation

If you use this work, please cite our paper:

```bibtex
@article{nigam2026medaiddialog,
  title={MedAidDialog: A Multilingual Multi-Turn Medical Dialogue Dataset for Accessible Healthcare},
  author={Nigam, Shubham Kumar and Sarkar, Suparnojit and Patel, Piyush},
  journal={arXiv preprint arXiv:2603.24132},
  year={2026}
}
```

## Disclaimer

This system is intended for **research purposes only**.  
It is **not a replacement for professional medical advice**.

Users should always **consult a qualified medical professional** for diagnosis and treatment decisions.
