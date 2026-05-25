# 🍳 AICOOK™ — Strict Allergen-Safe AI Cookbook

An AI-powered cookbook that generates recipes **guaranteed free of**:
- 🥚 Eggs (and all derivatives)
- 🍗 Chicken & all poultry (chicken stock, turkey, duck, etc.)
- 🌾 Wheat & white wheat flour (and all wheat derivatives)
- 🥛 Milk & all dairy (butter, cream, cheese, yoghurt, ghee, lactose)
- 🥬 Greens & vegetables (leafy greens, onions, garlic, tomatoes, peppers, etc.)

Built for users with **strict allergy requirements**, not preference-based avoidance.

---

## How safety is enforced

Defence-in-depth, three layers:

1. **Prompt-level guardrail** (`src/prompts.py`)
   The system prompt instructs Claude with an explicit exclusion list and tells
   it which substitutes to use (coconut milk for dairy, rice flour for wheat,
   tamari for soy sauce, etc.).

2. **Post-generation regex scan** (`src/allergen_guard.py`)
   Every generated recipe is scanned against a context-aware regex covering
   ingredients and derivatives. Safe multi-word terms (e.g. `coconut milk`,
   `black pepper`) are stripped before the forbidden-term scan so they
   don't trigger false positives. Negation/warning lines (`"NOT regular soy
   sauce"`) are excluded from the scan.

3. **Display gate** (`app.py`)
   If the scan returns any forbidden tokens, the recipe is **blocked
   entirely** and the user is shown an error. Safe recipes get a verified
   badge.

The 10 hand-curated starter recipes are scanned at display time too — if any
of them ever drift outside the rules, they are silently hidden.

---

## Project layout

```
AICOOK/
├── app.py                          # Main Streamlit app
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   ├── config.toml                 # Brand colours
│   └── secrets.toml.example        # Copy to secrets.toml and fill in
├── src/
│   ├── __init__.py
│   ├── allergen_guard.py           # Context-aware allergen scanner
│   ├── prompts.py                  # System + user prompt builders
│   ├── recipe_library.py           # 10 curated starter recipes
│   ├── pdf_export.py               # ReportLab PDF rendering
│   └── feedback.py                 # EmailJS feedback widget
├── recipes/
│   └── starter_cookbook.md         # Plain-Markdown copy of all 10 recipes
└── assets/
    └── (empty — drop logos/images here if needed)
```

---

## Local setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure secrets
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit .streamlit/secrets.toml and add your real ANTHROPIC_API_KEY

# 3. Run
streamlit run app.py
```

---

## Deploy to Streamlit Community Cloud

1. Push this folder to a GitHub repo (e.g. `Aymankh1977/aicook`).
2. Go to https://share.streamlit.io → **New app**.
3. Point it at the repo and `app.py`.
4. In **Advanced settings → Secrets**, paste:

   ```toml
   ANTHROPIC_API_KEY = "sk-ant-..."

   [emailjs]
   public_key  = "..."
   service_id  = "..."
   template_id = "..."
   ```

5. Deploy. Autodeploy on push to `main` is enabled by default.

---

## EmailJS feedback (optional)

The feedback widget on the **About** tab uses [EmailJS](https://www.emailjs.com)
so feedback is sent to your inbox **without any backend**.

1. Create an EmailJS account, service, and template.
2. Add the three IDs to `[emailjs]` in your secrets.
3. The widget activates automatically.

If secrets are missing, the widget shows a friendly placeholder instead of
crashing — useful for local development.

---

## Limitations

- This tool is **not** a substitute for clinical allergy advice.
- Always cross-check ingredient labels of any packaged products you use
  (canned coconut milk, tamari, etc.) — some products contain trace
  allergens or shared-facility warnings.
- The regex scanner errs on the side of false-positives (blocking) over
  false-negatives (missing). If a legitimate recipe gets blocked, regenerate.

---

## Brand

`BRAND_NAME` is defined once at the top of `app.py`. Change it there and
it propagates to the header, footer, PDF metadata, and EmailJS source tag.
