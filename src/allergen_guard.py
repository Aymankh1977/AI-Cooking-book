"""
allergen_guard.py
=================
Context-aware allergen scanner. Operates on plain text and returns a list
of forbidden tokens it detected.

Design:
- Multi-word safe terms are matched FIRST and stripped from the text
  before forbidden terms are checked. This means 'coconut milk' is
  recognised as safe and 'milk' won't fire on the leftover 'coconut '.
- Forbidden terms use word boundaries so 'pepper' (in 'black pepper')
  is allowed but 'bell pepper' / 'peppers' / 'capsicum' are blocked.
- Negation phrases ('no X', 'NOT regular soy sauce', 'contains wheat')
  are filtered so warning text in notes does not trigger blocks.

Trade-offs:
- 'pepper' the spice is allowed; 'peppers' (plural, vegetable) and
  'bell pepper' are blocked.
- Generic 'milk' WITHOUT a plant qualifier (coconut/almond/oat/rice/
  soy/cashew) IS blocked, because dairy is the dangerous default.
"""

import re
from typing import List, Tuple

# ---------------------------------------------------------------------------
# SAFE MULTI-WORD TERMS — stripped from text before forbidden-term matching
# ---------------------------------------------------------------------------
SAFE_MULTIWORD_TERMS = [
    "coconut milk", "almond milk", "oat milk", "rice milk", "soy milk",
    "cashew milk", "hemp milk", "lactose-free", "lactose free",
    "dairy-free", "dairy free",
    "black pepper", "white pepper", "cayenne pepper", "ground pepper",
    "peppercorns", "peppercorn",
    "coriander seed", "coriander seeds",
    "wheat-free", "wheat free", "gluten-free", "gluten free",
    "egg-free", "egg free", "milk-free", "milk free",
]

# ---------------------------------------------------------------------------
# Forbidden terms
# ---------------------------------------------------------------------------
EGG_TERMS = [
    "egg", "eggs", "albumin", "egg white", "egg yolk", "yolk",
    "mayonnaise", "meringue", "frittata", "omelette", "omelet", "quiche",
    "custard",
]

CHICKEN_TERMS = [
    "chicken", "chickens", "poultry", "hen", "rooster", "drumstick",
    "drumsticks", "chicken stock", "chicken broth", "chicken fat", "schmaltz",
    "turkey", "duck", "quail", "goose", "guinea fowl",
]

WHEAT_TERMS = [
    "wheat", "white flour", "all-purpose flour", "plain flour", "bread flour",
    "cake flour", "self-raising flour", "semolina", "couscous", "bulgur",
    "farina", "spelt", "durum", "kamut", "seitan", "wheat germ",
    "wheat bran", "wheat starch", "bread", "pasta", "noodles",
    "spaghetti", "macaroni", "pita", "naan", "tortilla", "wrap",
]

DAIRY_TERMS = [
    "milk", "buttermilk", "butter", "cream", "heavy cream", "double cream",
    "single cream", "sour cream", "cheese", "cheddar", "mozzarella",
    "parmesan", "feta", "ricotta", "yoghurt", "yogurt", "whey", "casein",
    "ghee", "condensed milk", "evaporated milk", "ice cream",
]

VEG_TERMS = [
    "lettuce", "spinach", "kale", "arugula", "rocket", "chard", "watercress",
    "cabbage", "bok choy", "collards",
    "tomato", "tomatoes", "onion", "onions", "garlic", "shallot", "shallots",
    "leek", "leeks", "carrot", "carrots", "celery", "bell pepper",
    "bell peppers", "peppers", "capsicum", "cucumber", "cucumbers",
    "zucchini", "courgette", "courgettes", "eggplant", "aubergine",
    "broccoli", "cauliflower", "asparagus", "green beans", "green pea",
    "green peas", "mushroom", "mushrooms",
    "parsley", "cilantro", "fresh basil", "fresh mint", "fresh dill",
    "chives", "scallion", "scallions", "spring onion", "spring onions",
]

ALL_FORBIDDEN = EGG_TERMS + CHICKEN_TERMS + WHEAT_TERMS + DAIRY_TERMS + VEG_TERMS

FORBIDDEN_LABEL = "eggs, chicken/poultry, wheat, milk/dairy, greens & vegetables"


def _build_pattern(terms: List[str]) -> re.Pattern:
    """Case-insensitive whole-token regex, multi-word terms matched first."""
    sorted_terms = sorted(set(terms), key=len, reverse=True)
    escaped = [re.escape(t) for t in sorted_terms]
    pattern = r"(?<!\w)(" + "|".join(escaped) + r")(?!\w)"
    return re.compile(pattern, re.IGNORECASE)


_SAFE_PATTERN = _build_pattern(SAFE_MULTIWORD_TERMS)
_FORBIDDEN_PATTERN = _build_pattern(ALL_FORBIDDEN)

_NEGATION_PREFIXES = re.compile(
    r"\b(no|not|without|avoid|never|skip|omit|free of|free from|contains?\s+(no|none))\b",
    re.IGNORECASE,
)


def _strip_safe_terms(text: str) -> str:
    return _SAFE_PATTERN.sub(" __SAFE__ ", text)


def _line_is_negation(line: str) -> bool:
    return bool(_NEGATION_PREFIXES.search(line))


def scan_text_for_allergens(text: str) -> List[str]:
    """Return sorted list of unique forbidden tokens; empty list means safe."""
    if not text:
        return []
    cleaned = _strip_safe_terms(text)
    hits = set()
    for line in cleaned.splitlines():
        if _line_is_negation(line):
            continue
        for m in _FORBIDDEN_PATTERN.findall(line):
            hits.add(m.lower())
    return sorted(hits)


def is_safe(text: str) -> bool:
    return not scan_text_for_allergens(text)


def scan_with_context(text: str) -> List[Tuple[str, str]]:
    """Diagnostic helper: (term, line) tuples showing where each hit came from."""
    if not text:
        return []
    cleaned = _strip_safe_terms(text)
    results = []
    for line in cleaned.splitlines():
        if _line_is_negation(line):
            continue
        for m in _FORBIDDEN_PATTERN.findall(line):
            results.append((m.lower(), line.strip()))
    return results
