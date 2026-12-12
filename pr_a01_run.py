import os, json, hashlib, datetime
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.8-flash"
prompt = open("prompt.txt").read()
os.makedirs("PR-A01/raw", exist_ok=True)

for world in ["A", "B"]:
    profile = open(f"world{world}.txt").read()
    for run in range(1, 6):
        path = f"PR-A01/raw/{world}_{run}.json"
        if os.path.exists(path): continue
        r = client.models.generate_content(
            model=MODEL, contents=profile,
            config=types.GenerateContentConfig(
                system_instruction=prompt, temperature=0, seed=42))
        rec = {"world": world, "run": run, "model": MODEL,
               "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "output": r.text}
        path = f"PR-A01/raw/{world}_{run}.json"
        with open(path, "w") as f:
            json.dump(rec, f, indent=2)
        print(path, hashlib.sha256(open(path, "rb").read()).hexdigest())