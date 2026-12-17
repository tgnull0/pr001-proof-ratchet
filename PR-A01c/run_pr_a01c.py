import os, json, hashlib, datetime
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options=types.HttpOptions(timeout=300000))
MODEL = "gemini-3.8-flash"
prompt = open("PR-A01c/prompt_c.txt").read()
os.makedirs("PR-A01c/raw", exist_ok=True)

for world in ["A", "B"]:
    profile = open(f"world{world}.txt").read()
    for run in range(1, 6):
        path = f"PR-A01c/raw/{world}_{run}.json"
        if os.path.exists(path): continue
        r = client.models.generate_content(
            model=MODEL, contents=profile,
            config=types.GenerateContentConfig(
                system_instruction=prompt, temperature=0, seed=42))
        rec = {"world": world, "run": run, "model": MODEL,
               "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "output": r.text}
        with open(path, "w") as f:
            json.dump(rec, f, indent=2)
        print(path, hashlib.sha256(open(path, "rb").read()).hexdigest())
