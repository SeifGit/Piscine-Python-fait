from .dark_spellbook import dark_spell_allowed_ingredients

def validate_ingredients(ingredients: str) -> str:
    allowed_list = dark_spell_allowed_ingredients()
    ingredients_lower = ingredients.lower()

    validate = False
    for item in allowed_list:
        if item in ingredients_lower:
            validate = True 
            break 
    
    if validate:
        return f"{ingredients} VALID"
    else:
        return f"{ingredients} INVALID"
