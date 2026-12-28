from academy.chat import ask 
from concurrent.futures import ThreadPoolExecutor
import time

ROUTES = {
    "repair": "You are a bike mechanic. Explain the fix in clear, numbered steps.",
    "sales": "You are a bike salesperson. Ask about needs and budget before recommending.",
    "support": "You are a customer service agent. Be polite and ask for the order number.",
}
QUESTIONS = [
    "my breaks squeeze",
    "I need a bike to run a thriatlon",
    "my order has not arrived yet"
]


def main():
    start = time.perf_counter()
    
   
    with ThreadPoolExecutor(max_workers=len(QUESTIONS)) as executor:
        result = executor.map(classify_the_question, QUESTIONS)   
        answers = dict(zip(QUESTIONS, result))
    
    print(answers)     
    print(f"took: {time.perf_counter() - start}")
    
def classify_the_question(question) :
    if not question :
        raise ValueError(f"plese provide question ")
    categories = ",".join(ROUTES)
    prompt = f"""
You should dispatch a request to the appropriate department.    
Which department should handle the question: {question}?
<categories>
    {categories}
</categories>
Reply with only the category name, nothing else.
    """
    answer = ask(prompt).strip().lower()
    if not answer in ROUTES :
        raise ValueError(f"the category {answer} is not valid")
    return answer

if __name__ == "__main__":
    main()
    