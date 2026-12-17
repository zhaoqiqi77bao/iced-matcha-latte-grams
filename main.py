import os
os.makedirs("/output", exist_ok=True)
recipe = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water at 75°C, 180g cold whole milk, 10g honey, 120g ice.
Sift matcha into a bowl, add water and honey, whisk in fast W strokes until smooth and frothy. Fill a glass with ice, pour in milk, then slowly pour matcha over the top for clean layers. Stir before drinking.
Tip: keep matcha:water:milk at 1:15:45; 75°C water keeps it sweet, not bitter.
"""
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe)
print(recipe)
