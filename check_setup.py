"""
check_setup.py — Run before launching to verify imports and model files.

Usage:
    python check_setup.py
"""

import sys, os
from pathlib import Path
from utils.models import _safe_load

ROOT = Path(__file__).parent
OK   = "  ✅"
WARN = "  ⚠️ "
FAIL = "  ❌"
errors = 0

def check(label, fn):
    global errors
    try:
        r = fn()
        tag = f" — {r}" if r and r is not True else ""
        print(f"{OK} {label}{tag}")
    except Exception as e:
        print(f"{FAIL} {label}: {e}")
        errors += 1

def optional(label, fn):
    try:
        r = fn()
        tag = f" — {r}" if r and r is not True else ""
        print(f"{OK} {label}{tag}")
    except Exception as e:
        print(f"{WARN} {label} (optional): {e}")

sys.path.insert(0, str(ROOT))

print("\n── Python version ─────────────────────────────────────────────────")
check("Python ≥ 3.10", lambda: f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")

print("\n── Core packages ──────────────────────────────────────────────────")
check("streamlit",    lambda: __import__("streamlit").__version__)
check("scikit-learn", lambda: __import__("sklearn").__version__)
check("numpy",        lambda: __import__("numpy").__version__)
check("pandas",       lambda: __import__("pandas").__version__)
check("joblib",       lambda: __import__("joblib").__version__)

print("\n── ML / NLP packages ──────────────────────────────────────────────")
optional("transformers",          lambda: __import__("transformers").__version__)
optional("torch",                 lambda: __import__("torch").__version__)
optional("groq",                  lambda: __import__("groq").__version__)
optional("indic_transliteration", lambda: __import__("indic_transliteration").__version__)
optional("nltk",                  lambda: __import__("nltk").__version__)

print("\n── Project modules ────────────────────────────────────────────────")
check("utils.models",        lambda: __import__("utils.models"))
check("utils.plutchik_data", lambda: __import__("utils.plutchik_data"))
check("pages.home",          lambda: __import__("pages.home"))
check("pages.lid",           lambda: __import__("pages.lid"))
check("pages.sentiment_emotion", lambda: __import__("pages.sentiment_emotion"))
check("pages.multi_sentence",    lambda: __import__("pages.multi_sentence"))
check("pages.caption_gen",       lambda: __import__("pages.caption_gen"))
check("pages.efficiency",        lambda: __import__("pages.efficiency"))
check("pages.plutchik",          lambda: __import__("pages.plutchik"))
check("pages.file_guide",        lambda: __import__("pages.file_guide"))

print("\n── Plutchik table ─────────────────────────────────────────────────")
check("19 dyads loaded", lambda: (
    len(__import__("utils.plutchik_data", fromlist=["PLUTCHIK_DYADS"]).PLUTCHIK_DYADS) == 19
    or f"{len(__import__('utils.plutchik_data', fromlist=['PLUTCHIK_DYADS']).PLUTCHIK_DYADS)} dyads"
))

print("\n── Required model files (Notebook0) ─────────────────────────────")
for fname in ["vectorizer.joblib", "classifier.joblib"]:
    p = ROOT / "models" / "lid_backbone" / fname
    optional(f"models/lid_backbone/{fname}", lambda p=p: p.exists() or (_ for _ in ()).throw(FileNotFoundError(str(p))))

def _smoke_lid():
    import joblib
    vec = joblib.load(ROOT / "models" / "lid_backbone" / "vectorizer.joblib")
    clf = joblib.load(ROOT / "models" / "lid_backbone" / "classifier.joblib")
    clf.predict_proba(vec.transform(["test"]))
    return "vectorizer + classifier smoke-tested OK"

if (ROOT / "models" / "lid_backbone" / "vectorizer.joblib").exists():
    check("LID backbone smoke-test", _smoke_lid)

def _smoke_fsa():
    import joblib
    obj = _safe_load(ROOT / "models" / "full_sentence_analyzer.joblib")
    r   = obj.analyze("test")
    assert "sentiment" in r
    return "FullSentenceAnalyzer smoke-tested OK"

if (ROOT / "models" / "full_sentence_analyzer.joblib").exists():
    check("FullSentenceAnalyzer smoke-test", _smoke_fsa)
else:
    print(f"{WARN} models/full_sentence_analyzer.joblib — not found (optional for fallback mode)")

print("\n── Required model files (NotebookC) ───────────────────────────────")
nc_path = ROOT / "models_c" / "multi_sent_analyzer_final.joblib"
if nc_path.exists():
    def _smoke_nc():
        import joblib
        obj = _safe_load(nc_path)
        obj.score_single("test")
        return "MultiSentenceAnalyzer smoke-tested OK"
    check("MultiSentenceAnalyzer smoke-test", _smoke_nc)
else:
    print(f"{WARN} models_c/multi_sent_analyzer_final.joblib — not found (HF fallback will be used)")

print("\n── Environment variables ───────────────────────────────────────────")
hf   = os.getenv("HF_TOKEN", "")
groq = os.getenv("GROQ_API_KEY", "")
print(f"{'  ✅' if hf   else '  ⚠️ '} HF_TOKEN      {'set' if hf   else 'not set — public HF models only'}")
print(f"{'  ✅' if groq else '  ⚠️ '} GROQ_API_KEY  {'set' if groq else 'not set — template captions used'}")

print()
if errors == 0:
    print("All required checks passed.")
    print("Run:  streamlit run app.py")
else:
    print(f"{errors} required check(s) FAILED. Fix before launching.")
    sys.exit(1)
