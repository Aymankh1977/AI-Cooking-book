"""
recipe_library.py
=================
10 hand-curated starter recipes. Each is checked against allergen_guard at
display time — if any term slips through, that recipe is hidden.
"""

import streamlit as st


STARTER_RECIPES = [
    # 1
    {
        "id": "spiced_lamb_rice",
        "title": "Spiced Lamb & Basmati Rice",
        "meal": "Dinner",
        "cuisine": "Middle Eastern",
        "time_min": 35,
        "servings": 4,
        "ingredients": [
            "500 g lamb mince",
            "2 cups basmati rice, rinsed",
            "3 cups water or beef stock",
            "2 tbsp olive oil",
            "1 tsp ground cumin",
            "1 tsp ground coriander seed",
            "1/2 tsp ground cinnamon",
            "1/2 tsp ground allspice",
            "1/4 tsp ground black pepper",
            "1 tsp salt",
            "1/3 cup pine nuts, toasted",
            "1/4 cup raisins (optional)",
        ],
        "steps": [
            "Heat olive oil in a heavy pan over medium-high heat.",
            "Add lamb mince, break it up, and brown for 6–8 minutes.",
            "Stir in cumin, coriander seed, cinnamon, allspice, pepper, and salt; cook 1 minute.",
            "Add rice and stir to coat with the spiced lamb fat.",
            "Pour in water or beef stock, bring to a boil, then reduce to a low simmer.",
            "Cover tightly and cook 15 minutes. Remove from heat and rest, covered, 10 minutes.",
            "Fluff with a fork, top with pine nuts and raisins, and serve.",
        ],
        "notes": "Pine nuts add the classic Levantine finish. Swap to slivered almonds if preferred.",
    },
    # 2
    {
        "id": "salmon_lemon_rice",
        "title": "Pan-Seared Salmon with Lemon Rice",
        "meal": "Dinner",
        "cuisine": "Mediterranean",
        "time_min": 25,
        "servings": 2,
        "ingredients": [
            "2 salmon fillets (about 150 g each), skin on",
            "1 cup jasmine rice",
            "2 cups water",
            "Juice of 1 lemon",
            "2 tbsp olive oil",
            "1/2 tsp ground turmeric",
            "1/2 tsp salt",
            "1/4 tsp ground black pepper",
            "1 tsp sumac",
        ],
        "steps": [
            "Rinse rice; bring water to a boil with turmeric and a pinch of salt.",
            "Add rice, reduce heat, cover, and simmer 12 minutes. Rest 5 minutes off heat.",
            "Pat salmon dry. Season with salt, pepper, and sumac.",
            "Heat olive oil in a non-stick pan over medium-high. Sear salmon skin-side down 4 minutes.",
            "Flip and cook 2–3 minutes more, until just opaque in the centre.",
            "Stir lemon juice into the rice. Plate rice and top with salmon.",
        ],
        "notes": "Sumac brings a bright, lemony tang without needing fresh herbs.",
    },
    # 3
    {
        "id": "beef_coconut_curry",
        "title": "Slow-Simmered Beef & Coconut Curry",
        "meal": "Dinner",
        "cuisine": "Asian",
        "time_min": 90,
        "servings": 4,
        "ingredients": [
            "700 g stewing beef, cut into 3-cm cubes",
            "2 cans (400 ml each) full-fat coconut milk",
            "2 tbsp coconut oil",
            "1 tbsp ground coriander seed",
            "2 tsp ground cumin",
            "1 tsp ground turmeric",
            "1 tsp paprika",
            "1/2 tsp chilli flakes (adjust to taste)",
            "1 cinnamon stick",
            "4 cardamom pods, lightly crushed",
            "1 tsp salt",
            "Cooked white rice, to serve",
        ],
        "steps": [
            "Heat coconut oil in a heavy pot over medium-high. Brown beef in batches; set aside.",
            "Lower heat to medium. Add coriander seed, cumin, turmeric, paprika, chilli flakes, cinnamon, and cardamom; toast 30 seconds.",
            "Return beef to the pot. Pour in coconut milk and salt; stir to combine.",
            "Bring to a gentle simmer, cover, and cook on low for 75 minutes, stirring occasionally.",
            "Uncover for the final 10 minutes to thicken the sauce.",
            "Discard cinnamon stick and cardamom pods. Serve over rice.",
        ],
        "notes": "Coconut milk replaces dairy beautifully — rich, silky, and lactose-free.",
    },
    # 4
    {
        "id": "shrimp_saffron_rice",
        "title": "Saffron Shrimp & Rice",
        "meal": "Dinner",
        "cuisine": "Mediterranean",
        "time_min": 30,
        "servings": 3,
        "ingredients": [
            "400 g large shrimp/prawns, peeled and deveined",
            "1.5 cups basmati rice",
            "3 cups water",
            "Generous pinch saffron threads",
            "3 tbsp olive oil",
            "1 tsp paprika",
            "1/2 tsp ground cumin",
            "1/2 tsp salt",
            "Juice of 1/2 lemon",
            "2 tbsp slivered almonds, toasted",
        ],
        "steps": [
            "Steep saffron in 2 tbsp warm water for 5 minutes.",
            "Rinse rice. Bring water to a boil, add rice and saffron water, cover, simmer 12 minutes. Rest 5 minutes.",
            "Toss shrimp with paprika, cumin, and salt.",
            "Heat olive oil in a pan over medium-high. Add shrimp; cook 90 seconds per side until pink.",
            "Squeeze lemon over the shrimp off heat.",
            "Fluff rice, top with shrimp, scatter almonds, and serve.",
        ],
        "notes": "Saffron gives the rice a luxurious golden colour and aroma — no dairy needed.",
    },
    # 5
    {
        "id": "chickpea_potato_stew",
        "title": "Spiced Chickpea & Potato Stew",
        "meal": "Lunch",
        "cuisine": "Middle Eastern",
        "time_min": 40,
        "servings": 4,
        "ingredients": [
            "2 cans (400 g each) chickpeas, drained and rinsed",
            "500 g potatoes, peeled and diced into 2-cm cubes",
            "3 tbsp olive oil",
            "1 tbsp ground cumin",
            "1 tsp ground coriander seed",
            "1 tsp paprika",
            "1/2 tsp ground turmeric",
            "1/2 tsp ground cinnamon",
            "1/4 tsp chilli flakes",
            "1 tsp salt",
            "3 cups water",
            "Juice of 1 lemon",
            "2 tbsp tahini (optional, to swirl on top)",
        ],
        "steps": [
            "Heat olive oil in a large pot over medium heat.",
            "Add all dry spices and salt; toast 30 seconds until fragrant.",
            "Add potatoes; stir to coat in spiced oil, cook 5 minutes.",
            "Add chickpeas and water. Bring to a simmer.",
            "Cover and cook 20 minutes, until potatoes are tender.",
            "Uncover; mash a few chickpeas against the side of the pot to thicken. Stir in lemon juice.",
            "Ladle into bowls and swirl tahini on top.",
        ],
        "notes": "Chickpeas are legume seeds — they are NOT vegetables, so they sit safely inside this menu.",
    },
    # 6
    {
        "id": "tuna_rice_bowl",
        "title": "Seared Tuna Rice Bowl",
        "meal": "Lunch",
        "cuisine": "Asian",
        "time_min": 20,
        "servings": 2,
        "ingredients": [
            "2 tuna steaks (about 150 g each)",
            "1 cup jasmine rice",
            "2 cups water",
            "2 tbsp tamari (wheat-free soy sauce)",
            "1 tbsp toasted sesame oil",
            "1 tbsp rice vinegar",
            "1 tsp grated fresh ginger (optional)",
            "1 tsp toasted sesame seeds",
            "1/4 tsp chilli flakes",
            "1 tbsp avocado oil for searing",
        ],
        "steps": [
            "Rinse rice; bring water to a boil, add rice, cover, simmer 12 minutes. Rest 5 minutes.",
            "Whisk tamari, sesame oil, rice vinegar, ginger, and chilli flakes in a small bowl.",
            "Pat tuna dry. Heat avocado oil in a pan over high heat until smoking.",
            "Sear tuna 60–90 seconds per side for rare-to-medium-rare. Rest 2 minutes; slice.",
            "Spoon rice into bowls. Top with sliced tuna, drizzle dressing, and scatter sesame seeds.",
        ],
        "notes": "Use TAMARI, not regular soy sauce — regular soy sauce contains wheat.",
    },
    # 7
    {
        "id": "lamb_polenta",
        "title": "Slow-Braised Lamb Shanks with Creamy Polenta",
        "meal": "Dinner",
        "cuisine": "Mediterranean",
        "time_min": 120,
        "servings": 4,
        "ingredients": [
            "4 lamb shanks",
            "3 tbsp olive oil",
            "2 cups beef stock",
            "1 cup water",
            "2 tsp ground cumin",
            "1 tsp ground coriander seed",
            "1 tsp paprika",
            "1/2 tsp ground cinnamon",
            "1 tsp salt",
            "1/2 tsp ground black pepper",
            "— Polenta —",
            "1 cup coarse polenta",
            "4 cups water",
            "1 tsp salt",
            "2 tbsp olive oil",
        ],
        "steps": [
            "Preheat oven to 160 °C (320 °F).",
            "Pat lamb shanks dry, season with salt and pepper. Sear in olive oil in a heavy oven-safe pot until deeply browned on all sides.",
            "Add cumin, coriander seed, paprika, and cinnamon; toast 30 seconds.",
            "Pour in beef stock and water. Cover and braise in the oven for 2 hours, until meat is falling off the bone.",
            "For polenta: bring water and salt to a boil. Whisk in polenta in a steady stream.",
            "Reduce heat to low; cook 25–30 minutes, stirring often, until thick and creamy. Stir in olive oil.",
            "Plate polenta, top with a lamb shank, and spoon over the pan juices.",
        ],
        "notes": "Olive-oil-finished polenta achieves a creamy texture with zero dairy.",
    },
    # 8
    {
        "id": "fish_tacos_rice",
        "title": "Cumin-Spiced Fish over Coconut Rice",
        "meal": "Dinner",
        "cuisine": "Latin American",
        "time_min": 30,
        "servings": 3,
        "ingredients": [
            "500 g firm white fish (cod, haddock, or pollock), cut into chunks",
            "1.5 cups jasmine rice",
            "1 can (400 ml) coconut milk plus enough water to make 3 cups total liquid",
            "1 tsp salt (divided)",
            "2 tbsp olive oil",
            "1.5 tsp ground cumin",
            "1 tsp paprika",
            "1/2 tsp chilli powder",
            "1/4 tsp ground black pepper",
            "Juice of 1 lime",
        ],
        "steps": [
            "Combine rice, the coconut milk and water mixture, and 1/2 tsp salt in a pot. Bring to a boil.",
            "Reduce heat, cover, simmer 12 minutes. Rest 5 minutes off heat; fluff.",
            "Toss fish chunks with cumin, paprika, chilli powder, pepper, and remaining 1/2 tsp salt.",
            "Heat olive oil in a non-stick pan over medium-high. Add fish; cook 2–3 minutes per side until opaque.",
            "Squeeze lime over the fish off heat.",
            "Plate coconut rice and top with the spiced fish.",
        ],
        "notes": "Coconut rice replaces buttered or creamed rice with full lactose-free richness.",
    },
    # 9
    {
        "id": "coconut_rice_pudding",
        "title": "Coconut Rice Pudding with Cinnamon & Almonds",
        "meal": "Dessert",
        "cuisine": "Any",
        "time_min": 35,
        "servings": 4,
        "ingredients": [
            "3/4 cup short-grain rice (arborio or pudding rice)",
            "1 can (400 ml) full-fat coconut milk",
            "1.5 cups almond milk (or oat milk)",
            "1/3 cup sugar (adjust to taste)",
            "1/2 tsp ground cinnamon",
            "1/4 tsp ground cardamom",
            "1/2 tsp vanilla extract",
            "Pinch of salt",
            "2 tbsp toasted flaked almonds",
            "1 tbsp raisins (optional)",
        ],
        "steps": [
            "Combine rice, coconut milk, almond milk, sugar, cinnamon, cardamom, and salt in a saucepan.",
            "Bring to a gentle simmer over medium-low heat, stirring often.",
            "Cook uncovered 25–30 minutes, stirring frequently, until rice is tender and pudding is thick.",
            "Stir in vanilla. Spoon into bowls.",
            "Top with toasted flaked almonds and raisins.",
        ],
        "notes": "Coconut + almond milk gives this dessert classic creaminess without any dairy.",
    },
    # 10
    {
        "id": "lentil_rice_mejadra",
        "title": "Cumin Lentils & Rice (Simplified Mejadra)",
        "meal": "Lunch",
        "cuisine": "Middle Eastern",
        "time_min": 45,
        "servings": 4,
        "ingredients": [
            "1 cup brown or green lentils, rinsed",
            "1 cup basmati rice, rinsed",
            "4 cups water (divided)",
            "1/4 cup olive oil",
            "2 tsp ground cumin",
            "1 tsp ground coriander seed",
            "1 tsp ground cinnamon",
            "1/2 tsp ground allspice",
            "1/2 tsp ground turmeric",
            "1.5 tsp salt",
            "1/4 tsp ground black pepper",
        ],
        "steps": [
            "Bring 2.5 cups water to a boil. Add lentils; reduce heat and simmer uncovered 15 minutes (lentils should be firm, not fully soft). Drain.",
            "In the same pot, heat olive oil over medium. Add cumin, coriander seed, cinnamon, allspice, turmeric, salt, and pepper; toast 30 seconds.",
            "Add drained lentils and rice; stir to coat in spiced oil.",
            "Add remaining 1.5 cups water. Bring to a boil, then cover and reduce heat to very low.",
            "Cook 15 minutes. Remove from heat and rest, covered, 10 minutes.",
            "Fluff and serve warm.",
        ],
        "notes": "A complete plant-based protein dish — lentils and rice together cover the essential amino acids.",
    },
]


def load_starter_recipes():
    return STARTER_RECIPES


def render_recipe_card(r: dict) -> None:
    """Render one recipe as a Streamlit expander card."""
    with st.expander(f"🍽️  **{r['title']}**  ·  {r['meal']}  ·  {r['time_min']} min  ·  {r['servings']} servings"):
        st.markdown(f"*Cuisine: {r['cuisine']}*")
        st.markdown("**Ingredients**")
        for ing in r["ingredients"]:
            st.markdown(f"- {ing}")
        st.markdown("**Instructions**")
        for i, step in enumerate(r["steps"], 1):
            st.markdown(f"{i}. {step}")
        if r.get("notes"):
            st.info(f"**Notes:** {r['notes']}")
