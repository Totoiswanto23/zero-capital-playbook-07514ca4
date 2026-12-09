"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic: stdlib only, no network, no reads outside this file.
Entry text is fixed: 989 chars, md5 1a3a5260119fec038bb3b38e1b79f3f2.
"""

import os

PLAYBOOK = """72-HOUR $500 PLAYBOOK: SELL 4X $125 'MISSED-CALL TEXT-BACK + BOOKING PAGE' TO DENTAL CLINICS. 4X$125=$500, $0 UPFRONT, PAID ON COMPLETION VIA STRIPE.
H0-6 BUILD: In free Claude, build a one-page booking page with missed-call auto-reply SMS. Deploy free on Netlify Drop. Deliverable: live demo + SMS template.
H6-12 FIND: On Google Maps, list 40 clinics with no online booking. Buyer: clinic owner. Pain: after-hours callers hit voicemail and book a rival. Emails off clinic sites.
H12-36 OUTREACH: Send 40 emails via Gmail. Subject: 'Missed calls book elsewhere - 2-min demo'. Body: 'Hi [Name], [Clinic] after-hours callers hit voicemail and book elsewhere. I built a booking page + auto-reply text-back: [demo link]. $125 once, only when live. Reply YES for your Stripe link. - [Your Name]'
H36-60 CLOSE: Per YES, send a Stripe link for $125. On payment, clone demo, swap name, phone, hours, deliver live page in 2 hours.
H60-72 COLLECT: 4 paid = $500. Send each the live link + SMS text."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
