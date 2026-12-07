# RPG Cloud Suite (SAO, SAO V2 & System RPG)

Clean, Streamlit Community Cloud-ready repository containing all three RPG versions:
- `sao/app.py` — **SAO (Fractured Overlay / SAO Mockup)**
- `sao_v2/app.py` — **SAO V2 (SAO Sandbox v2)** — *Resumes at Oxford Mine - Exit Junction (Banki Lv. 3)*
- `system_rpg/app.py` — **System RPG: The Third System** — *Resumes at 100 Belvidere Ave Slag-Citadel (Jarl Banki Lv. 0, Protocol Beta) with all 16 interactive Mana & 3-Pillar Magic Reserves*

## Deploy Free on Streamlit Community Cloud (No Credit Card)
1. Push this folder to a GitHub repository (e.g., `sliner87-debug/rpg-cloud-suite`).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app** three times (once per version), setting **Main file path** to:
   - `sao/app.py`
   - `sao_v2/app.py`
   - `system_rpg/app.py`
4. In each app's **Settings -> Secrets**, paste your free Google AI Studio key (no credit card required):
   ```toml
   GEMINI_API_KEY = "your_free_gemini_api_key_here"
   ```
5. Use the **💾 Cloud Save Backup / Restore** expander in the sidebar to download/upload `save_game.json` or `system_rpg.db` anytime so container restarts never lose your progress.
