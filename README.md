# Follow up finder

A small Python tool that helps me see who I need to follow up with.

## What it does

- Shows the counts of my contacts in each stage
- Flags possible duplicates
- Lists who is due for a follow up
- Suggests a touch by date that skips weekends and holidays

Words used here:

- A stage is where someone is in my outreach, for example Outreach, Connected, Thanked or Info Interview.
- Due for a follow up means that 7 or more days have passed since my last touch.
- Possible duplicates means a contact is listed more than once.
- The touch by date is when I should reach out to a contact again.

## How to run it

You need Python 3. Nothing else to install.

1. Open this repository in a GitHub Codespace. A Codespace is a cloud hosted development environment that lets you write, run and debug code from a web browser or a local editor.
2. In the terminal, type: python3 follow_up_finder.py. The terminal is the box at the bottom of the Codespace.
3. The program reads sample_contacts.csv, a file of fictional contacts. It then shows the counts of contacts in each stage, possible duplicates, who is due for a follow up, and a touch by date for the others.

## What it does not do

- It does not send messages or contact anyone
- It does not change any of my records

## Privacy

Every row in sample_contacts.csv is fictional. My real contacts stay in a private folder. Git is a free version control tool that tracks changes in your files over time. A .gitignore file keeps that folder out of Git. I proved it works with a decoy file, which is a fake file that I put in private to see if Git would ignore it.
