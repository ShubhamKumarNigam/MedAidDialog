# MedAidDialog: A Multilingual Multi-Turn Medical Dialogue Dataset for Accessible Healthcare <!--(MeLLM@ACL2026)-->

<img width="1200" height="830" alt="Screenshot 2026-05-24 at 6 27 31 PM" src="https://github.com/user-attachments/assets/a7d1522f-ec09-4b43-9ddc-c34f69467532" />

<!-- 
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
-->
Conversational medical AI could extend preliminary health guidance to populations with limited clinician access, but existing medical dialogue corpora are monolingual or bilingual, largely template-driven, and blind to patient context. We introduce **MedAidDialog**, a parallel multi-turn medical dialogue dataset spanning 18 languages across South Asian, Middle Eastern, and other underrepresented language families, built by extending the **MDDial** corpus with LLM-generated synthetic consultations conditioned on patient pre-context. Building on this resource we release **MedAidLM**, a LoRA-tuned 4-bit quantized model that runs on consumer hardware and is validated by MBBS-qualified evaluators for clinical safety. Our central finding concerns why performance collapses in low-resource scripts: rule-based lexical normalization lifts the macro-average from 46.46\% to 80.82\%, showing that most apparent diagnostic failure is orthographic (mis-transliteration, script mixing, tokenizer corruption) rather than a failure of clinical reasoning. Telugu alone resists this correction, isolating genuine diagnostic error from surface error.
<!-- 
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
-->
