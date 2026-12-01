# Demo data

Fills Sanad with realistic example content for demos. **Everything here is invented**:
names, posts and questions. No real person's data.

What it loads: 16 member accounts (no email, so nobody can sign in with them), 13 room
posts with 29 photos across six cities, 8 tips, 14 community questions with 20 answers and
votes, 6 buddy profiles, and 4 members marked open to work. Text is in Arabic, English,
Urdu, Hindi and Bengali. The room photos are drawn illustrations, not photos of real places.

## Run it (on the PC that hosts Supabase)

**It deletes ALL existing data first, including every account.** It makes a backup in
`~/backups` before deleting anything and stops if the backup is empty.

```bash
bash run-demo-seed.sh 9665XXXXXXXX
```

The number (digits only) becomes the WhatsApp contact on every demo room, buddy and
open-to-work member, so demo taps reach you instead of a stranger. Without it, the
placeholder `966500000000` is used.

Steps: backup (database + stored files) → delete uploaded files through the Storage API →
`wipe.sql` → upload `photos/` → `demo-seed.sql`. Running it again starts over from scratch.

## Change the content

Edit the lists in `gen.py`, then `python3 gen.py .` to rewrite `demo-seed.sql`.
Answer and vote times are set to "just now" because the Top Helpers board only counts the
current month; run the script again in a new month if the board looks empty.
