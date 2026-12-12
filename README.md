# Job Shield

AI-powered checker for fraudulent job and internship postings.
Built for AI BuildFest 2026, Track 01 (AI for Trust & Security), PS 01.

Live app: https://my-app-2w80ul.adaptionlabs.app

## What it does
A user pastes a job or internship posting and gets a verdict (Suspicious or
Likely genuine), a risk level, reasons with the triggering phrases
highlighted, and advice on what to verify before applying.

## How it was built
- Data: labelled postings from the Kaggle ["Real or Fake Job Posting Prediction" dataset](https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction) by shivamb (not included here). Download `fake_job_postings.csv` from there and run `prepare_data.py` to create the training file (1,954 training rows, 200 held out).
- Model: a Qwen3 model fine-tuned with Adaption AutoScientist on the
  prepared dataset.
- Interface: Job Shield, built and hosted on Adaption, showing the model's
  verdict, reasons and raw output.
- rules.py: keyword rules for fee requests, WhatsApp or Telegram contact,
  sensitive-data requests and similar signs. app.py is a small local
  Streamlit app that uses these rules only.

## Results
10 of 10 correct on 10 held-out postings (5 fake, 5 genuine). This is a
small sample, so treat it as a quick check, not proof of accuracy.

## Limitations
The training data is older and mostly not India-specific, so newer scams may
be missed. Some reasons can be wrong. Results are an AI estimate, not proof.

## Run the local rule checker
pip install pandas streamlit
python -m streamlit run app.py



## Team
Ch. Suvan [add teammates here]
