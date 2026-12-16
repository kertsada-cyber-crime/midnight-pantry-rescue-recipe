import os

CARD = """MIDNIGHT GARLIC BUTTER SOY NOODLES
Serves 1 - 12 minutes

Ingredients
- 1 pack instant noodles, seasoning packet discarded
- 1 tbsp butter
- 2 garlic cloves, minced
- 1 tbsp soy sauce
- 1 tsp brown sugar
- 1 large egg, beaten
- Pinch chilli flakes (optional)

Method
1. Cook noodles in boiling water for 3 minutes. Save 2 tbsp of the water, then drain.
2. Melt butter in a pan over medium-low heat. Add garlic and cook 30 seconds until fragrant, not browned.
3. Stir in soy sauce, brown sugar and the saved water until the sugar dissolves.
4. Add noodles and toss for 1 minute until every strand looks glossy.
5. Push noodles aside, pour egg into the centre and scramble for 1 minute until set, then mix through and serve at once.

Pro tip: That saved water is starchy, so it thickens the sauce and helps it cling to the noodles. Measure it before draining, because once the noodles are gone it is too late.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
