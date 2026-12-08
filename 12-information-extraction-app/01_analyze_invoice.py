"""
Demo 3: Analyze a document in code.

- Sends the contractor invoice to the prebuilt invoice analyzer
- Waits for the long-running operation to finish
- Prints the first few lines of the markdown (the text version of the page)
- Prints every field the analyzer found, with its confidence score

The analyzer ID is the only thing that decides what comes back.
"""
from common import analyze_file, show_fields

FILE_NAME = "contractor-invoice.pdf"
ANALYZER_ID = "prebuilt-invoice"

print(f"Analyzing {FILE_NAME} with {ANALYZER_ID}...")
result = analyze_file(FILE_NAME, ANALYZER_ID)

# A PDF comes back as one content item.
content = result.contents[0]

# 1. The markdown: the same text the portal showed.
print("\n--- First lines of the markdown ---")
for line in (content.markdown or "").splitlines()[:8]:
    print(line)

# 2. The fields: the business values, each with a confidence from 0 to 1.
print("\n--- Fields ---")
show_fields(content.fields)
