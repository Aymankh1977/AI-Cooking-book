"""
AICOOK™ — AI Cookbook for Strict Allergen-Safe Cooking
=======================================================
Generates recipes that NEVER contain:
  - Eggs (or any egg derivatives: albumin, lecithin from egg, mayo, meringue)
  - Chicken (or any poultry: turkey, duck, quail, chicken stock/broth/fat)
  - Wheat (or any wheat derivative: white flour, semolina, couscous, bulgur,
    farina, spelt, durum, seitan, soy sauce w/ wheat)
  - Milk / Dairy (or any derivative: butter, cream, cheese, yoghurt, whey,
    casein, ghee, lactose)
  - Greens & vegetables (leafy greens, salad veg, peppers, onions, garlic,
    carrots, tomatoes, etc.)

Architecture mirrors the DentEdTech™ stack pattern:
  - Streamlit Community Cloud deployment
  - Anthropic API via st.secrets
  - EmailJS-ready feedback hook (client-side)
  - Single BRAND_NAME constant
  - Modular src/ layout
"""

import streamlit as st
from anthropic import Anthropic

from src.allergen_guard import scan_text_for_allergens, FORBIDDEN_LABEL
from src.prompts import build_system_prompt, build_user_prompt
from src.recipe_library import load_starter_recipes, render_recipe_card
from src.pdf_export import recipe_to_pdf_bytes
from src.feedback import render_feedback_widget

# ---------------------------------------------------------------------------
# Brand constant — change in ONE place, propagates everywhere
# ---------------------------------------------------------------------------
BRAND_NAME = "AICOOK™"
TAGLINE = "Strict allergen-safe AI cookbook"

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title=f"{BRAND_NAME} — {TAGLINE}",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .main-title { font-size: 2.4rem; font-weight: 800; color: #B8350E; margin-bottom: 0; }
    .tagline    { font-size: 1.05rem; color: #555; margin-top: 0; margin-bottom: 1.2rem; }
    .allergen-banner {
        background: #FFF4E5;
        border-left: 5px solid #B8350E;
        padding: 0.8rem 1rem;
        border-radius: 4px;
        margin-bottom: 1rem;
        font-size: 0.95rem;
    }
    .safe-badge {
        background: #1B5E20;
        color: white;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .unsafe-badge {
        background: #B71C1C;
        color: white;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown(f'<div class="main-title">🍳 {BRAND_NAME}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="tagline">{TAGLINE}</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="allergen-banner">
      <b>Strict allergen-free guarantee:</b> Every recipe — generated or library —
      excludes <b>eggs, chicken/poultry, wheat, milk &amp; all dairy</b>, plus
      <b>greens &amp; vegetables</b>. A post-generation safety scan blocks any
      output that mentions a forbidden ingredient.
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Session state init
# ---------------------------------------------------------------------------
if "generated_recipe" not in st.session_state:
    st.session_state.generated_recipe = None
if "generation_blocked" not in st.session_state:
    st.session_state.generation_blocked = False
if "blocked_reason" not in st.session_state:
    st.session_state.blocked_reason = []

# ---------------------------------------------------------------------------
# Sidebar — controls
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Recipe Settings")

    meal_type = st.selectbox(
        "Meal type",
        ["Breakfast", "Lunch", "Dinner", "Snack", "Dessert", "Side dish"],
    )
    cuisine = st.selectbox(
        "Cuisine style",
        ["Any", "Middle Eastern", "Mediterranean", "Asian", "Latin American",
         "British", "Comfort food"],
    )
    protein = st.multiselect(
        "Preferred protein (pick any)",
        ["Beef", "Lamb", "Fish", "Shrimp/Prawns", "Tuna", "Salmon",
         "Legumes (lentils, chickpeas, beans)", "Rice-based", "No preference"],
        default=["Beef"],
    )
    cook_time = st.slider("Max cook time (minutes)", 10, 120, 30, step=5)
    servings = st.slider("Servings", 1, 8, 2)

    st.markdown("---")
    st.caption("**Always excluded:** eggs · chicken · wheat · milk/dairy · greens/veggies")

# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["🤖 Generate Recipe", "📖 Starter Library (10)", "ℹ️ About"])

# ---------------------------------------------------------------------------
# Tab 1 — Generate
# ---------------------------------------------------------------------------
with tab1:
    st.subheader("Generate a new allergen-safe recipe")

    extra_request = st.text_area(
        "Anything specific? (optional)",
        placeholder="e.g. 'something warm and spicy', 'kid-friendly', 'budget-friendly'",
        height=80,
    )

    if st.button("✨ Generate recipe", type="primary", use_container_width=True):
        try:
            client = Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
        except (KeyError, FileNotFoundError):
            st.error(
                "🔑 ANTHROPIC_API_KEY not found in Streamlit secrets. "
                "Add it via *Manage app → Settings → Secrets* before generating."
            )
            st.stop()

        system_prompt = build_system_prompt()
        user_prompt = build_user_prompt(
            meal_type=meal_type,
            cuisine=cuisine,
            protein=protein,
            cook_time=cook_time,
            servings=servings,
            extra=extra_request,
        )

        with st.spinner("Cooking up something safe…"):
            try:
                resp = client.messages.create(
                    model="claude-sonnet-4-5",
                    max_tokens=1500,
                    system=system_prompt,
                    messages=[{"role": "user", "content": user_prompt}],
                )
                recipe_text = resp.content[0].text
            except Exception as e:
                st.error(f"API error: {e}")
                st.stop()

        # Post-generation allergen scan — defence in depth
        issues = scan_text_for_allergens(recipe_text)
        if issues:
            st.session_state.generation_blocked = True
            st.session_state.blocked_reason = issues
            st.session_state.generated_recipe = None
        else:
            st.session_state.generation_blocked = False
            st.session_state.blocked_reason = []
            st.session_state.generated_recipe = recipe_text

    # Display
    if st.session_state.generation_blocked:
        st.error(
            f"🚫 Generation blocked — the model produced a recipe mentioning forbidden "
            f"ingredients: **{', '.join(st.session_state.blocked_reason)}**. "
            "Please regenerate."
        )
    elif st.session_state.generated_recipe:
        st.markdown('<span class="safe-badge">✓ ALLERGEN-SAFE — VERIFIED</span>',
                    unsafe_allow_html=True)
        st.markdown("---")
        st.markdown(st.session_state.generated_recipe)

        st.markdown("---")
        col_a, col_b = st.columns(2)
        with col_a:
            pdf_bytes = recipe_to_pdf_bytes(
                st.session_state.generated_recipe, brand=BRAND_NAME
            )
            st.download_button(
                "📥 Download as PDF",
                data=pdf_bytes,
                file_name="aicook_recipe.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        with col_b:
            st.download_button(
                "📥 Download as Markdown",
                data=st.session_state.generated_recipe,
                file_name="aicook_recipe.md",
                mime="text/markdown",
                use_container_width=True,
            )

# ---------------------------------------------------------------------------
# Tab 2 — Starter library
# ---------------------------------------------------------------------------
with tab2:
    st.subheader("Starter recipe library — 10 allergen-safe recipes")
    st.caption("Hand-curated, allergen-scanned at load time.")

    recipes = load_starter_recipes()

    # Safety check at load — never display an unsafe recipe
    safe_recipes = []
    for r in recipes:
        body = r["title"] + "\n" + "\n".join(r["ingredients"]) + "\n" + "\n".join(r["steps"])
        if not scan_text_for_allergens(body):
            safe_recipes.append(r)

    st.success(f"✓ {len(safe_recipes)} of {len(recipes)} recipes passed allergen scan")

    for r in safe_recipes:
        render_recipe_card(r)

# ---------------------------------------------------------------------------
# Tab 3 — About
# ---------------------------------------------------------------------------
with tab3:
    st.subheader(f"About {BRAND_NAME}")
    st.markdown(f"""
**{BRAND_NAME}** is a strict allergen-safe AI cookbook. Every recipe — whether
hand-curated or AI-generated — is verified against an exclusion list of
**{FORBIDDEN_LABEL}**.

### How the safety check works
1. **Prompt-level guardrail** — the AI is instructed never to use forbidden ingredients.
2. **Post-generation scan** — every recipe is checked against a word-boundary regex
   list covering ingredients and their derivatives.
3. **Display gate** — recipes that fail are blocked entirely; safe recipes get a
   verified badge.

### Stack
- Streamlit + Anthropic Python SDK
- Claude Sonnet 4.5 as the recipe engine
- ReportLab for PDF export
- EmailJS (client-side) for user feedback

### Limitations
This tool is **not** a substitute for clinical allergy advice. Always cross-check
ingredient labels of any packaged products you use.
    """)

    st.markdown("---")
    render_feedback_widget()

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("---")
st.caption(f"{BRAND_NAME} · Built with Streamlit + Claude · "
           f"Allergen safety verified at generation and display time.")
