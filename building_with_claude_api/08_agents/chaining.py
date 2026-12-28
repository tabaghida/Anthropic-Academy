from academy.chat import ask
import time

TOPIC = "Write an article for a sport platform where we examine how the world of cycling has developed in the past 30years"

RULES = [
    "no emojis",
    "professional and skilled tone",
    "at most 100 words",
]

def main() :
    start = time.perf_counter();
    article = ask(TOPIC)
    
    for rule in RULES : 
        article = refine_article(rule, article)    
    print(article)
    print(f"Took: {time.perf_counter() - start}s")

def refine_article(rule, article) : 
    if not rule : raise ValueError("no rule to apply")
    prompt = f"""
    Read the 
    <article>
        {article}
    </article>
    and make sure the rule 
    <rule>
        {rule}
    </rule>
    is applied without exceptions. 
    Return only the article, without comments.
    """
    return ask(prompt)


if __name__ == "__main__":
    main()