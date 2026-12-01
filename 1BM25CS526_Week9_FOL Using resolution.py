
def resolution():
    # Knowledge Base
    facts = ["Human(Socrates)"]

    # Rule: All humans are mortal
    rule = "Human(x) -> Mortal(x)"

    # Query
    query = "Mortal(Socrates)"

    # Resolution
    if "Human(Socrates)" in facts and "Human(x) -> Mortal(x)" == rule:
        result = True
    else:
        result = False

    print("Query:", query)
    print("Resolution:", result)


resolution()

output

Query: Mortal(Socrates)
Resolution: True
