# Marathi NLP Pipeline — Streamlit App (v2)

End-to-end demo built from all four notebooks. Every page uses real notebook artefacts.

## Notebook → App mapping

| Notebook | Artefacts produced | Pages using them |
|----------|-------------------|-----------------|
| **Notebook0** | `models/lid_backbone/` · `models/full_sentence_analyzer.joblib` | LID · Sentiment & Emotion · Caption Generator |
| **NotebookA** | `output_gold/benchmark_comparison.csv` · `ablation_results.csv` | Efficiency |
| **NotebookB** | `output_bench/efficiency_benchmark.csv` · `error_*.csv` | Efficiency |
| **NotebookC** | `models_c/multi_sent_analyzer_final.joblib` · `output_c/*.csv` | Multi-Sentence Analysis |

## Pages

| Page | Source | What it shows |
|------|--------|---------------|
| 🏠 Home | All | Architecture diagram linking all notebooks |
| 🔤 Language ID | Notebook0 backbone | Word-level MAR/ENG/UNDEF tags + confidence |
| 💬 Sentiment & Emotion | Notebook0 FullSentenceAnalyzer | LID + sentiment + emotion + Plutchik compound |
| 📝 Multi-Sentence Analysis | NotebookC MultiSentenceAnalyzer | Sentiment arc + emotion arc + aggregation |
| 🎭 Caption Generator | Notebook0 MemeGenerator + Groq | Social media captions |
| 📊 Efficiency & Error Analysis | NotebookA + NotebookB CSVs | Benchmark + ablation + live timing |
| 🌀 Plutchik Dyads | NotebookC Section 7 | Wheel + lookup + 19-dyad table + matrix |
| 📁 File Guide | All | Live file-existence checks, no false ✅ |

## Setup

```bash
# 1. Run notebooks in Colab (in order):
#    Notebook0 → NotebookA → NotebookB → NotebookC

# 2. Download and place output folders:
marathi_nlp_app_v2/
├── models/                        ← from Notebook0
│   ├── lid_backbone/
│   │   ├── vectorizer.joblib
│   │   ├── classifier.joblib
│   │   └── model_scores.joblib
│   ├── full_sentence_analyzer.joblib
│   ├── sentence_analyzer.joblib
│   └── social_analyzer.joblib
├── models_c/                      ← from NotebookC
│   └── multi_sent_analyzer_final.joblib
├── output_bench/                  ← from NotebookB
│   ├── efficiency_benchmark.csv
│   ├── error_analysis.csv
│   ├── error_by_length.csv
│   ├── error_by_chartype.csv
│   └── confusion_pairs.csv
├── output_gold/                   ← from NotebookA
│   ├── benchmark_comparison.csv
│   └── ablation_results.csv
├── output_c/                      ← from NotebookC
│   ├── eval_sentiment.csv
│   ├── eval_emotion.csv
│   └── demo_results.csv
└── app.py

# 3. Install dependencies:
pip install -r requirements.txt

# 4. Set environment variables:
export HF_TOKEN=hf_xxxxxxxxxxxx       # for gated HF models
export GROQ_API_KEY=gsk_xxxxxxxxxxxxx # for LLM captions (optional)

# 5. Verify setup:
python check_setup.py

# 6. Launch:
streamlit run app.py
```

## Key fixes vs old version

- **Model loading** — every loader checks files exist, smoke-tests them, never shows false ✅
- **Demo buttons** — all samples use `st.session_state` to pre-populate `st.text_area`
- **Real notebook outputs** — CSVs from NotebookA/B loaded live; static fallback tables shown clearly labelled as estimates when files missing
- **Caption generator** — full `MemeGenerator` pipeline: LID tags → emotion → Groq LLM → social media captions
- **Multi-sentence** — uses `MultiSentenceAnalyzer.analyze()` from NotebookC; sentiment arc, emotion arc, aggregated weights, per-sentence table with reliability flags
- **Plutchik** — SVG wheel + interactive lookup + full 19-dyad table + coverage matrix
- **Single router** — `st.sidebar.radio` in `app.py`, no page conflicts
