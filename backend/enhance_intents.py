import json

# Load the current HTML intents
with open("data/html_intents.json", "r") as f:
    data = json.load(f)

# Find and enhance the html_headings intent
for intent in data["intents"]:
    if intent["tag"] == "html_headings":
        # Add example-focused patterns
        intent["patterns"].extend([
            "write a h1 tag",
            "h1 tag example",
            "show me h1 example",
            "h1 example",
            "give me a h1 example"
        ])
        # Enhance response with actual code
        intent["responses"] = [
            "HTML headings are defined with the <h1> to <h6> tags. <h1> is the most important heading, and <h6> is the least important.\n\nExample:\n<h1>This is a Main Heading</h1>\n<h2>This is a Subheading</h2>\n<h3>This is a smaller heading</h3>"
        ]

# Add a new general examples intent
new_intent = {
    "tag": "html_examples",
    "patterns": [
        "Give me an example",
        "Show me an example",
        "Can you give me an example?",
        "Example please",
        "Show example",
        "Code example",
        "provide an example"
    ],
    "responses": [
        "Here's a complete HTML example:\n\n<!DOCTYPE html>\n<html>\n<head>\n  <title>My Page</title>\n</head>\n<body>\n  <h1>Welcome!</h1>\n  <p>This is a paragraph.</p>\n  <a href='https://example.com'>Click here</a>\n</body>\n</html>"
    ]
}

data["intents"].append(new_intent)

# Save the enhanced version
with open("data/html_intents.json", "w") as f:
    json.dump(data, f, indent=4)

print("Enhanced HTML intents with examples!")
