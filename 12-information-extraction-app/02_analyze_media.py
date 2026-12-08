"""
Demo 4: Analyze an image, a call, and a video in code.

- Photo: the custom stormDamagePhoto analyzer from Video 11
- Call: the prebuilt call center analyzer (transcript with speakers, summary, sentiment)
- Video: the prebuilt video search analyzer (one content item per segment)

Every file uses the same analyze_file() helper. Only the analyzer ID changes.
"""
from common import CUSTOM_IMAGE_ANALYZER, analyze_file, ms_to_time, show_fields

# ---------------------------------------------------------------------------
# 1. Photo: a custom analyzer is called exactly like a prebuilt one.
# ---------------------------------------------------------------------------
print(f"Analyzing storm-damage.jpg with {CUSTOM_IMAGE_ANALYZER}...")
photo = analyze_file("storm-damage.jpg", CUSTOM_IMAGE_ANALYZER)

print("\n=== Photo ===")
show_fields(photo.contents[0].fields)

# ---------------------------------------------------------------------------
# 2. Call: fields plus a transcript. Each line says who spoke.
# ---------------------------------------------------------------------------
print("\nAnalyzing customer-call.mp3 with prebuilt-callCenter...")
call = analyze_file("customer-call.mp3", "prebuilt-callCenter")
call_content = call.contents[0]

print("\n=== Call ===")
show_fields(call_content.fields)

print("\n  Transcript:")
for phrase in call_content.transcript_phrases or []:
    print(f"  [{ms_to_time(phrase.start_time_ms)}] {phrase.speaker}: {phrase.text}")

# ---------------------------------------------------------------------------
# 3. Video: one content item per segment, so the code loops.
#    Video takes the longest to analyze.
# ---------------------------------------------------------------------------
print("\nAnalyzing inspection-walkthrough.mp4 with prebuilt-videoSearch...")
video = analyze_file("inspection-walkthrough.mp4", "prebuilt-videoSearch")

print(f"\n=== Video: {len(video.contents)} segment(s) ===")
for segment in video.contents:
    start = ms_to_time(segment.start_time_ms)
    end = ms_to_time(segment.end_time_ms)
    print(f"\n  Segment {start} to {end}")
    if segment.fields:
        show_fields(segment.fields, indent="    ")
    else:
        # No fields on this segment, so show the start of its markdown instead.
        first_line = next((line for line in (segment.markdown or "").splitlines() if line.strip()), "")
        print(f"    {first_line}")
