from academy.chat import ask
import time
from concurrent.futures import ThreadPoolExecutor

PART = "A bottle holder for a bicycle. It must be light, cheap, survive rain and grip the bottle on rough roads."

CRITERIA = {
    "metal": "strength, weight, corrosion resistance, machining cost",
    "polymer": "flexibility, UV resistance, moulding cost, long-term wear",
    "ceramic": "hardness, brittleness, heat resistance, production cost",
    "composite": "strength-to-weight ratio, durability, impact resistance, manufacturing cost",
    "wood": "weight, water resistance, durability, cost",
}



def main():      
    start = time.perf_counter()
   
    with ThreadPoolExecutor(max_workers=len(CRITERIA)) as executor:
        results = executor.map(create_and_run_prompt, CRITERIA)
        parallel_obj = dict(zip(CRITERIA, results))
        print(f"Took {time.perf_counter() - start}s")
    for material, score in parallel_obj.items():
        print(f"--- {material} ---\n{score}\n")
    evaluation_prompt = analyze_evaluation(
        parallel_obj["metal"], 
        parallel_obj["polymer"],
        parallel_obj["ceramic"],
        parallel_obj["composite"],
        parallel_obj["wood"]
        )
    evaluation_answer= ask(evaluation_prompt)
    print(evaluation_answer)

    
def analyse_prompt(material: str) -> str:
    if not material : raise ValueError("Provide a material")
    prompt = f"""
I need you to evaluate if the {material} is suitable for the {PART}
<criteria>
{CRITERIA[material]}
</criteria> 

If the material is a broad category, pick the most suitable common type and name it. Do not ask questions.

return an scale 1 to 10. 

Only evaluate the material provided without any other variation.

Provide a short explanation 80 words of why the material is or is not suitable for the part.
End your answer with exactly this line, in plain text without bold:
Score: <whole number>/10
"""
    return prompt

def analyze_evaluation(metal, polymer, ceramic, composite, wood) -> str:
    prompt = f"""
Analyze these four scores and return the best suitable material for this {PART}
<scores material="metal">
{metal}
</scores>
<scores material="polymer">
{polymer}
</scores>
<scores material="ceramic">
{ceramic}
</scores>
<scores material="composite">
{composite}
</scores>
<scores material="wood">
{wood}
</scores>
Give an explanation of about 50 words along with the scores
    """
    return prompt
    
def create_and_run_prompt(material) -> str:
    prompt = analyse_prompt(material)
    answer = ask(prompt)
    
    if "Score:" not in answer : 
        raise ValueError(f"No score for {material}. Claude answered:\n{answer}")
    
    return answer
if __name__ == "__main__":
    main()