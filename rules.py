import re

# (pattern, points, reason)
RULES = [
    (r"(registration|application|processing|training|joining)\s+(fee|charge)s?|security deposit|refundable (deposit|amount)", 50, "Mentions a fee or deposit"),
    (r"whatsapp|telegram", 25, "Moves contact to WhatsApp or Telegram"),
    (r"[\w.+-]+@(gmail|yahoo|outlook|hotmail)\.com", 20, "Uses a free email address for recruiting"),
    (r"aadhaar|aadhar|pan card|\botp\b|bank (account|details)|cvv", 35, "Mentions sensitive ID, bank or OTP details"),
    (r"no (experience|interview|skills?) (needed|required)|guaranteed (job|placement|selection|income)", 20, "Promises selection or income too easily"),
    (r"(earn|salary|income).{0,40}(per day|daily|per hour)|like (youtube )?videos", 30, "Unusual pay claim or simple paid task"),
    (r"limited (slots|seats)|apply immediately|within 24 hours|urgent hiring", 10, "Pressures you to act fast"),
]

def check(text):
    hits, score = [], 0
    for pattern, points, reason in RULES:
        m = re.search(pattern, text, re.I)
        if m:
            score += points
            hits.append((reason, m.group(0)))
    score = min(score, 100)
    level = "High" if score >= 50 else "Medium" if score >= 20 else "Low"
    return level, score, hits