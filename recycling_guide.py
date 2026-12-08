"""
Recycling and disposal guidance for each waste category.

The trained model predicts one of six classes. This module maps the
predicted class to practical recycling / disposal instructions.
"""

RECYCLING_GUIDE = {
    "plastic": {
        "display_name": "Plastic",
        "icon": "🧴",
        "color": "#F4B400",
        "bin": "Plastic recycling bin (often yellow)",
        "recyclable": True,
        "steps": [
            "Empty the item completely and rinse off food or drink residue.",
            "Remove caps and pumps if your local recycler asks for it.",
            "Crush bottles and containers to save space.",
            "Check the resin code: #1 (PET) and #2 (HDPE) are the most widely recycled.",
        ],
        "avoid": [
            "Do not put plastic bags or wrappers in the recycling bin; return them to shop drop-off points.",
            "Heavily food-soiled containers should go to general waste.",
        ],
        "fact": "Recycling one ton of plastic can save around 5,000-8,000 kWh of energy.",
    },
    "paper": {
        "display_name": "Paper",
        "icon": "📄",
        "color": "#4285F4",
        "bin": "Paper recycling bin (often blue)",
        "recyclable": True,
        "steps": [
            "Keep paper clean and dry.",
            "Remove plastic windows, tape and binding.",
            "Flatten or stack sheets, newspapers and magazines.",
        ],
        "avoid": [
            "Greasy, wet or food-stained paper (tissues, napkins) cannot be recycled; compost it instead.",
            "Laminated or wax-coated paper goes to general waste.",
        ],
        "fact": "Paper can be recycled about 5-7 times before the fibres become too short.",
    },
    "cardboard": {
        "display_name": "Cardboard",
        "icon": "📦",
        "color": "#A0522D",
        "bin": "Paper/cardboard recycling bin (often blue)",
        "recyclable": True,
        "steps": [
            "Flatten boxes to save space.",
            "Remove tape, staples and plastic packaging.",
            "Keep cardboard dry; store it under cover before collection.",
        ],
        "avoid": [
            "Greasy parts of pizza boxes should be torn off and composted or put in general waste.",
            "Wax-coated cardboard is not recyclable with normal cardboard.",
        ],
        "fact": "Recycled cardboard uses about 75% less energy than making new cardboard.",
    },
    "glass": {
        "display_name": "Glass",
        "icon": "🍾",
        "color": "#0F9D58",
        "bin": "Glass recycling bin / bottle bank (often green)",
        "recyclable": True,
        "steps": [
            "Rinse bottles and jars.",
            "Remove metal or plastic lids and recycle them separately.",
            "Separate by colour (clear, green, brown) if your local facility requires it.",
            "Handle carefully; do not break glass before recycling.",
        ],
        "avoid": [
            "Window glass, mirrors, ceramics, light bulbs and drinking glasses are NOT accepted in bottle banks.",
            "Wrap broken glass in paper and dispose of it safely in general waste.",
        ],
        "fact": "Glass is 100% recyclable and can be recycled endlessly without loss of quality.",
    },
    "metal": {
        "display_name": "Metal",
        "icon": "🥫",
        "color": "#9E9E9E",
        "bin": "Metal / can recycling bin",
        "recyclable": True,
        "steps": [
            "Rinse food and drink cans.",
            "Aluminium and steel cans are both recyclable; crush them if possible.",
            "Clean aluminium foil and trays can be scrunched into a ball and recycled.",
            "Push sharp can lids inside the can for safe handling.",
        ],
        "avoid": [
            "Aerosol cans must be completely empty; never puncture them.",
            "Batteries and electronics are hazardous; take them to a special collection point.",
        ],
        "fact": "Recycling aluminium saves about 95% of the energy needed to make new aluminium.",
    },
    "organic": {
        "display_name": "Organic",
        "icon": "🥬",
        "color": "#6B8E23",
        "bin": "Organic / compost bin (often green or brown)",
        "recyclable": True,
        "steps": [
            "Put fruit and vegetable scraps, peels, tea leaves and eggshells in the compost bin.",
            "Home composting turns this waste into natural fertilizer in 2-3 months.",
            "Organic waste can also be used to produce biogas.",
        ],
        "avoid": [
            "Do not mix plastic bags, glass or metal with organic waste.",
            "Meat, bones and dairy may not suit home compost; follow local guidance.",
        ],
        "fact": "Food waste in landfills produces methane, a greenhouse gas far stronger than CO2.",
    },
}

LOW_CONFIDENCE_THRESHOLD = 0.50


def get_guidance(category):
    """Return the guidance dictionary for a predicted category."""
    return RECYCLING_GUIDE.get(category.lower())


def format_guidance_text(category, confidence=None):
    """Return the guidance as plain text (used in the notebook)."""
    g = get_guidance(category)
    if g is None:
        return f"No guidance available for '{category}'."
    lines = []
    header = f"{g['icon']} Predicted: {g['display_name']}"
    if confidence is not None:
        header += f" ({confidence * 100:.1f}% confidence)"
    lines.append(header)
    if confidence is not None and confidence < LOW_CONFIDENCE_THRESHOLD:
        lines.append("WARNING: low confidence - please check the item or take a clearer photo.")
    lines.append(f"Bin: {g['bin']}")
    lines.append(f"Recyclable: {'Yes' if g['recyclable'] else 'No'}")
    lines.append("What to do:")
    lines += [f"  - {s}" for s in g["steps"]]
    lines.append("Avoid:")
    lines += [f"  - {s}" for s in g["avoid"]]
    lines.append(f"Did you know? {g['fact']}")
    return "\n".join(lines)
