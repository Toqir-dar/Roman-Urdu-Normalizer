# Related work notes (Module 2 / final report)

Short bullets for the project report. Prefer citing the original paper or official page.

## Romanization & code-mixing

| Work | Why it matters for us |
|---|---|
| **Dakshina** (Roark et al., LREC 2020) — Google Research | Large romanization lexicon + parallel data for South Asian languages. We use it as an external roman↔native resource for Urdu-side mapping and sanity checks. |
| **Roman-Urdu-Parl** | Parallel Roman Urdu ↔ Urdu corpora; useful for transliteration baselines and vocabulary coverage. |
| **Hinglish / code-mix LID** (e.g. VarDial shared tasks; code-switched Twitter LID papers) | Word-level language ID (UR / EN / NE) is standard before or with normalization. Our Module 4 follows this framing. |
| **COMI-LINGUA / related code-mix MT** | Shows that noisy social code-mix needs dedicated preprocessing; motivates normalize-then-downstream. |

## Normalization & transliteration

| Work | Why it matters for us |
|---|---|
| Rule / lexicon Roman Urdu normalizers (various student & toolkit projects) | Strong cheap baseline; our Module 1 rules mirror this before any LLM. |
| Neural transliteration (seq2seq / ByT5-style character models) | Competitive for script conversion; we keep a dedicated transliteration stage (Module 6) separate from spelling normalization. |
| LoResMT / low-resource MT workshops | Encourages small models + LoRA rather than training large models from scratch — aligns with Qwen2.5-1.5B + LoRA/QLoRA. |

## LLMs, LoRA, confidence

| Work | Why it matters for us |
|---|---|
| **LoRA** (Hu et al., 2021) / **QLoRA** (Dettmers et al., 2023) | Parameter-efficient fine-tuning for instruction models on modest GPUs. |
| Instruction SFT on chat templates (Alpaca / Qwen chat formats) | Our `export_sft.py` pairs follow noisy → normalized instruction style. |
| Calibration / ECE / selective prediction | Confidence + abstain (Module 5) so bad normalizations can be withheld instead of poisoning downstream F1. |

## Evaluation & downstream

| Work | Why it matters for us |
|---|---|
| CER / WER / Char-BLEU / CHRF | Character- and word-level metrics for generative text normalization (Module 1 eval already). |
| UCI Roman Urdu Sentiment (and similar) | Downstream task: show that better normalization improves classifier F1 (Module 7). |
| Human agreement / gold audit | AI-only gold is risky; Module 2 samples human agreement on Claude-reviewed `test_social`. |

## How we position this project

1. **Social Roman Urdu** (not clean news romanization): spelling chaos + English + names.
2. **Pipeline**: rules → LoRA LLM → word LID → confidence → Urdu script → downstream F1.
3. **Gold discipline**: silver auto labels for train; human-checked sample on social test gold.
4. **Small open model + LoRA**, not a from-scratch ByT5-only story (supervisor guidance).

## Cite / link checklist (fill DOIs when writing the PDF)

- [ ] Dakshina LREC 2020  
- [ ] LoRA / QLoRA papers  
- [ ] At least one VarDial or code-switching LID paper  
- [ ] Roman-Urdu-Parl or equivalent corpus page  
- [ ] UCI Roman Urdu Sentiment dataset page  
