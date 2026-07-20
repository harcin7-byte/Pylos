from core.parser import Parser

parser = Parser()
tests = [
    "Hello",
    "What is Python?",
    "Translate hello to Hindi",
    "Summarize this article",
    "Search FastAPI documentation",
    "2+5*6-1"
]

for text in tests:
    result = parser.parse(text)
    print("-" * 50)
    print(f"Input      : {text}")
    print(f"Intent     : {result.intent}")
    print(f"Confidence : {result.confidence}")
    print(f"Raw Text   : {result.raw_text}")