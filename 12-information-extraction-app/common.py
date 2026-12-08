"""
Shared settings and helpers for the Video 12 scripts.

- Reads settings from the .env file
- Works out the Content Understanding endpoint from the project endpoint
- Creates the Content Understanding client (keyless, with DefaultAzureCredential)
- analyze_file(): sends a local file to an analyzer and waits for the result
- field_value(): turns any Content Understanding field into plain Python
- low_confidence_fields(): finds the fields a person should check
"""
import mimetypes
import os
from pathlib import Path

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.contentunderstanding import ContentUnderstandingClient

# Read settings from the .env file. load_dotenv() checks this folder first,
# then each folder above it, so the .env that VS Code for the Web creates
# at the workspace root is found automatically.
load_dotenv()

# The project endpoint looks like this:
#   https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
# Content Understanding is called on the resource, so it needs only the part
# before /api/projects. Nothing extra to copy into .env.
PROJECT_ENDPOINT = os.environ["AZURE_EXISTING_AIPROJECT_ENDPOINT"]
CU_ENDPOINT = PROJECT_ENDPOINT.split("/api/projects")[0].rstrip("/") + "/"

# The gpt-5 deployment that Content Understanding Studio created in Video 11.
# The deployment name has a random number on the end, so copy it exactly.
CHAT_DEPLOYMENT = os.getenv("AZURE_MODEL_DEPLOYMENT_NAME", "")

# The custom image analyzer built in Video 11. The ID is case sensitive.
CUSTOM_IMAGE_ANALYZER = os.getenv("CUSTOM_IMAGE_ANALYZER", "stormDamagePhoto")

# The sample files live in the Video 11 folder, so they're only in the repo once.
CLAIM_FILES_FOLDER = Path(
    os.getenv("CLAIM_FILES_FOLDER", Path(__file__).parent / ".." / "11-content-understanding")
).resolve()

# Fields below this confidence go on the needs review list.
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", "0.8"))

# One credential for every client. DefaultAzureCredential uses the identity
# you're signed in with. Content Understanding needs the Cognitive Services User
# role on the Foundry resource, even if you're the owner.
credential = DefaultAzureCredential()

cu_client = ContentUnderstandingClient(endpoint=CU_ENDPOINT, credential=credential)


def analyze_file(file_name, analyzer_id):
    """Send one local file to an analyzer and wait for the result."""
    file_path = CLAIM_FILES_FOLDER / file_name
    file_bytes = file_path.read_bytes()

    # Tell the service what kind of file this is (PDF, JPEG, MP3, MP4).
    content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"

    # Analysis is a long-running operation. The call returns a poller right away,
    # and poller.result() waits until the analyzer is done.
    poller = cu_client.begin_analyze_binary(
        analyzer_id=analyzer_id,
        binary_input=file_bytes,
        content_type=content_type,
    )
    return poller.result()


def field_value(field):
    """Turn a Content Understanding field into a plain Python value.

    Simple fields (text, numbers, dates) return their value. Lists and objects,
    like invoice line items, are converted one level at a time.
    """
    if field is None:
        return None
    if field.type == "array":
        return [field_value(item) for item in (field.value_array or [])]
    if field.type == "object":
        return {name: field_value(f) for name, f in (field.value_object or {}).items()}
    value = field.value
    # Dates and times aren't JSON friendly, so store them as text.
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return value


def show_fields(fields, indent="  "):
    """Print each field with its value and, when there is one, its confidence."""
    for name, field in (fields or {}).items():
        confidence = f"  (confidence {field.confidence:.2f})" if field.confidence is not None else ""
        if field.type in ("array", "object"):
            print(f"{indent}{name}:{confidence}")
            items = field.value_array if field.type == "array" else [field]
            for i, item in enumerate(items or []):
                if item.type == "object":
                    # A blank line between list items, like invoice line items.
                    if i > 0:
                        print()
                    show_fields(item.value_object, indent + "    ")
                else:
                    print(f"{indent}    {field_value(item)}")
        else:
            print(f"{indent}{name}: {field_value(field)}{confidence}")


def low_confidence_fields(fields, prefix=""):
    """Return every field with a confidence below the threshold.

    Not every field has a confidence. Extracted document fields do. Fields a
    model classifies or generates may not, so those are skipped here.
    """
    flagged = []
    for name, field in (fields or {}).items():
        full_name = f"{prefix}{name}"
        if field.confidence is not None and field.confidence < CONFIDENCE_THRESHOLD:
            flagged.append({
                "field": full_name,
                "value": field_value(field),
                "confidence": round(field.confidence, 2),
            })
        if field.type == "object":
            flagged += low_confidence_fields(field.value_object, f"{full_name}.")
        elif field.type == "array":
            for i, item in enumerate(field.value_array or []):
                if item.type == "object":
                    flagged += low_confidence_fields(item.value_object, f"{full_name}[{i}].")
    return flagged


def ms_to_time(ms):
    """Turn milliseconds into m:ss for transcripts and video segments."""
    seconds = int(ms or 0) // 1000
    return f"{seconds // 60}:{seconds % 60:02d}"
