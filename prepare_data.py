import os
import pandas as pd
from rules import check

df = pd.read_csv("fake_job_postings.csv").fillna("")
cols = ["title", "company_profile", "description", "requirements", "benefits", "salary_range"]
df["text"] = df[cols].apply(lambda r: "\n".join(f"{c}: {r[c]}" for c in cols if r[c])[:3000], axis=1)
df = df[["text", "fraudulent"]].drop_duplicates("text")

fake = df[df.fraudulent == 1]
real = df[df.fraudulent == 0].sample(len(fake) * 2, random_state=42)
data = pd.concat([fake, real]).sample(frac=1, random_state=42)

n_test = 200
test, train = data.iloc[:n_test], data.iloc[n_test:]
if os.path.exists("extra.csv"):
    train = pd.concat([train, pd.read_csv("extra.csv")])

def completion(row):
    _, _, hits = check(row.text)
    label = "Suspicious" if row.fraudulent == 1 else "Likely genuine"
    if hits:
        why = "; ".join(f'{reason} ("{phrase}")' for reason, phrase in hits)
    elif row.fraudulent == 1:
        why = "No obvious keyword flags, but the overall posting resembles known fraudulent ones"
    else:
        why = "No common warning signs found"
    return f"Verdict: {label}\nReasons: {why}.\nAdvice: Verify the company on its official website and never pay to apply."

out = pd.DataFrame({
    "prompt": "Assess this job posting for fraud:\n" + train.text,
    "completion": train.apply(completion, axis=1),
})
out.to_csv("train.csv", index=False)
test.to_csv("test.csv", index=False)
print(len(out), "training rows,", len(test), "test rows")