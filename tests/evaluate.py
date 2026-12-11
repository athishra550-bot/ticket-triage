"""Evaluate the live API against the 20 manually labelled examples."""
import json, os, urllib.request

API=os.getenv("API_URL","http://localhost:8000").rstrip("/")
DATA=os.path.join(os.path.dirname(__file__),"labelled_tickets.json")
FIELDS=("category","priority","sentiment","team")

def main():
    cases=json.load(open(DATA,encoding="utf-8"))
    totals={field:0 for field in FIELDS}
    correct={field:0 for field in FIELDS}
    for index,case in enumerate(cases,1):
        request=urllib.request.Request(
            API+"/api/triage",
            data=json.dumps({"text":case["text"]}).encode(),
            headers={"Content-Type":"application/json"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(request,timeout=60) as response:
                actual=json.loads(response.read())
        except Exception as exc:
            print(f"Ticket {index}: API error: {exc}")
            continue
        matched=[]
        for field in FIELDS:
            totals[field]+=1
            ok=actual.get(field)==case[field]
            correct[field]+=int(ok)
            if not ok: matched.append(f"{field}: expected {case[field]}, got {actual.get(field)}")
        print(f"{index:02d}. {'PASS' if not matched else 'CHECK'}" + (f" — {'; '.join(matched)}" if matched else ""))
    print("\nAccuracy:")
    for field in FIELDS:
        pct=100*correct[field]/totals[field] if totals[field] else 0
        print(f"  {field}: {correct[field]}/{totals[field]} = {pct:.1f}%")
    overall=100*sum(correct.values())/sum(totals.values()) if sum(totals.values()) else 0
    print(f"  Overall field accuracy: {overall:.1f}%")
    print("Note: run against the configured LLM model for a meaningful model evaluation.")

if __name__=="__main__": main()
