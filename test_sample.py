import pandas as pd

t = pd.read_csv("test.csv")
s = pd.concat([t[t.fraudulent == 1].sample(5, random_state=3),
               t[t.fraudulent == 0].sample(5, random_state=3)]).sample(frac=1, random_state=3)

with open("test_10.txt", "w", encoding="utf-8") as f, open("answers.txt", "w") as a:
    for i, (_, r) in enumerate(s.iterrows(), 1):
        f.write(f"##### POSTING {i} #####\n{r.text}\n\n")
        a.write(f"{i}: {'FAKE' if r.fraudulent == 1 else 'GENUINE'}\n")
print("done")