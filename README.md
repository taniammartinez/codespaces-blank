# Follow up finder

A small Python tool that helps me see who I need to follow up with.

## What it does

- Shows the counts of my contacts in each stage
- Flags possible duplicates
- Lists who is due for a follow up
- Suggests a touch by date that skips weekends and holidays

## How to run it

You need Python 3. Nothing else to install.

1. Open this repository in a GitHub Codespace.
2. In the terminal, type: python3 follow_up_finder.py
3. The program reads sample_contacts.csv, a file of fictional contacts. It then shows the counts of contacts in each stage, possible duplicates, who is due for a follow up, and a touch by date for the others.

## What it does not do

- It does not send messages or contact anyone
- It does not change any of my records

## Privacy

Every row in sample_contacts.csv is fictional. My real contacts stay in a private folder. A .gitignore file keeps that folder out of Git, and I proved it works with a decoy file.
