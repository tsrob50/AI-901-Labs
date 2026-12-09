"""
Demo 5: The claim intake app.

Four steps:
1. Route:     a table matches each claim file to an analyzer
2. Extract:   send each file to Content Understanding and keep the results
3. Check:     build one claim record, and put low-confidence values on a
              needs review list for a person to check
4. Summarize: send the claim record to the gpt-5 deployment, which writes a
              short summary for the adjuster, saved as an AI-generated draft

Output files: claim-record.json and claim-summary-AI-generated.md
"""
import json
from pathlib import Path

from azure.ai.projects import AIProjectClient

from common import (
    CHAT_DEPLOYMENT,
    CONFIDENCE_THRESHOLD,
    CUSTOM_IMAGE_ANALYZER,
    PROJECT_ENDPOINT,
    analyze_file,
    credential,
    field_value,
    low_confidence_fields,
    ms_to_time,
)

OUTPUT_FOLDER = Path(__file__).parent

# Check for the gpt-5 deployment name before analyzing anything, so the app
# doesn't spend time on all five files and then fail at the summary step.
if not CHAT_DEPLOYMENT:
    raise SystemExit(
        "AZURE_MODEL_DEPLOYMENT_NAME isn't set. Add it to your .env file with the full "
        "name of the gpt-5 deployment, including the number on the end. "
        "Find it in the Foundry portal under Build > Models."
    )
print(f"Summary model deployment: {CHAT_DEPLOYMENT}\n")

# ---------------------------------------------------------------------------
# Step 1, route: which analyzer handles which file.
# Want a different analyzer for a file? Change one line.
# ---------------------------------------------------------------------------
ROUTES = {
    "claim-form.pdf": "prebuilt-layout",            # our own form: text, tables, checkboxes
    "contractor-invoice.pdf": "prebuilt-invoice",   # invoice fields with confidence
    "storm-damage.jpg": CUSTOM_IMAGE_ANALYZER,      # custom: damage type, severity, hazard
    "customer-call.mp3": "prebuilt-callCenter",     # transcript with speakers, summary, sentiment
    "inspection-walkthrough.mp4": "prebuilt-videoSearch",  # one description per segment
}

# ---------------------------------------------------------------------------
# Step 2, extract: send each file and keep the results.
# A real app would run these at the same time. One after another keeps it simple.
# ---------------------------------------------------------------------------
results = {}
for file_name, analyzer_id in ROUTES.items():
    print(f"Analyzing {file_name} with {analyzer_id}...")
    results[file_name] = analyze_file(file_name, analyzer_id)
    print("  done")

# ---------------------------------------------------------------------------
# Step 3, check: build one claim record and the needs review list.
# ---------------------------------------------------------------------------
claim_record = {}
needs_review = []

for file_name, result in results.items():
    contents = result.contents
    first = contents[0]

    if file_name == "claim-form.pdf":
        # Layout has no fields. It returns the form as markdown, with the
        # table and checkboxes, and the summary model reads it from there.
        claim_record["claim_form"] = {"markdown": first.markdown}

    elif file_name == "customer-call.mp3":
        claim_record["customer_call"] = {
            "fields": {name: field_value(f) for name, f in (first.fields or {}).items()},
            "transcript": [
                f"[{ms_to_time(p.start_time_ms)}] {p.speaker}: {p.text}"
                for p in (first.transcript_phrases or [])
            ],
        }

    elif file_name == "inspection-walkthrough.mp4":
        # Video comes back as one content item per segment.
        claim_record["inspection_video"] = [
            {
                "start": ms_to_time(segment.start_time_ms),
                "end": ms_to_time(segment.end_time_ms),
                "fields": {name: field_value(f) for name, f in (segment.fields or {}).items()},
            }
            for segment in contents
        ]

    else:
        # The invoice and the photo: keep every field the analyzer returned.
        key = "contractor_invoice" if file_name.endswith(".pdf") else "damage_photo"
        claim_record[key] = {name: field_value(f) for name, f in (first.fields or {}).items()}

    # Anything the analyzer wasn't sure about goes to a person.
    for content in contents:
        for item in low_confidence_fields(content.fields):
            needs_review.append({"file": file_name, **item})

claim_record["needs_review"] = needs_review

record_path = OUTPUT_FOLDER / "claim-record.json"
record_path.write_text(json.dumps(claim_record, indent=2, default=str))
print(f"\nSaved {record_path.name}")
print(f"Fields below {CONFIDENCE_THRESHOLD} confidence: {len(needs_review)}")
for item in needs_review:
    print(f"  {item['file']}: {item['field']} = {item['value']} (confidence {item['confidence']})")

# ---------------------------------------------------------------------------
# Step 4, summarize: the gpt-5 deployment writes a draft for the adjuster.
# Same project client and Responses API call as the chat app in Video 7.
# ---------------------------------------------------------------------------
INSTRUCTIONS = """You help a home insurance claims adjuster.
You receive a claim record in JSON, built from a claim form, a contractor invoice,
a damage photo, a customer call, and an adjuster's inspection video.

Write a short summary for the adjuster:
- One paragraph: who the customer is, what happened, what is damaged, and what it costs.
- A short list of anything that doesn't match between the files.
- A short list called "Needs review" with every item in needs_review, or "None".
- A short list of anything important that is missing.

Use only facts in the claim record. If something isn't in the record, say it's missing.
Don't make a claim decision. The adjuster decides."""

print("\nWriting the adjuster summary...")
project = AIProjectClient(endpoint=PROJECT_ENDPOINT, credential=credential)
openai_client = project.get_openai_client()

response = openai_client.responses.create(
    model=CHAT_DEPLOYMENT,
    instructions=INSTRUCTIONS,
    input=json.dumps(claim_record, default=str),
)

# Label the output, so nobody mistakes the draft for a decision.
LABEL = "> AI-generated draft for adjuster review. Not a claim decision.\n\n"

summary_path = OUTPUT_FOLDER / "claim-summary-AI-generated.md"
summary_path.write_text("# Claim summary\n\n" + LABEL + response.output_text + "\n")

print(f"Saved {summary_path.name}\n")
print(LABEL + response.output_text)
