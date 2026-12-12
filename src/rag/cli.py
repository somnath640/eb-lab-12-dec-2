import argparse, os, sys, time
from .config import MODELS, ROOT

def doctor():
    ok = True
    def chk(name, fn):
        nonlocal ok
        try:
            print(f"[ok]   {name}: {fn()}")
        except Exception as e:
            ok = False; print(f"[FAIL] {name}: {e}")
    chk("python", lambda: sys.version.split()[0])
    chk("embedding model", lambda: __import__("sentence_transformers").SentenceTransformer("BAAI/bge-small-en-v1.5").get_sentence_embedding_dimension())
    chk("reranker", lambda: __import__("sentence_transformers").CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2").predict([("a","a")])[0])
    def key():
        if not os.environ.get("ANTHROPIC_API_KEY"): raise RuntimeError("ANTHROPIC_API_KEY missing (create .env)")
        return "set"
    chk("api key", key)
    if os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        c = anthropic.Anthropic(timeout=15, max_retries=0)
        for k, m in MODELS.items():
            def call(m=m):
                r = c.messages.create(model=m, max_tokens=32, messages=[{"role":"user","content":"Reply with the word ok."}])
                return f"{m} stop={r.stop_reason} text={r.content[-1].text!r} in={r.usage.input_tokens} out={r.usage.output_tokens}"
            chk(f"live call {k}", call)
    print("DOCTOR PASS" if ok else "DOCTOR FAIL"); return 0 if ok else 1

def main():
    p = argparse.ArgumentParser(prog="rag"); sub = p.add_subparsers(dest="cmd")
    sub.add_parser("doctor")
    a, _ = p.parse_known_args()
    if a.cmd == "doctor": sys.exit(doctor())
    p.print_help()
if __name__ == "__main__": main()
