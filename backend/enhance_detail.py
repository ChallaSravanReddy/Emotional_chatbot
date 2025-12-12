import json

# Load all HTML datasets
datasets = ['data/html_intents.json', 'data/html_comprehensive.json']

for dataset_path in datasets:
    try:
        with open(dataset_path, 'r') as f:
            data = json.load(f)
        
        # Enhance specific intents with more detailed responses
        for intent in data['intents']:
            # Add "in detail", "more detail", "explain more" patterns
            if 'patterns' in intent:
                tag = intent['tag']
                base_patterns = intent['patterns'].copy()
                
                # Add detail-seeking variations
                for pattern in base_patterns[:3]:  # Only for first few to avoid explosion
                    if 'what is' in pattern.lower() or 'explain' in pattern.lower():
                        intent['patterns'].append(pattern + ' in detail')
                        intent['patterns'].append(pattern + ' with example')
                        intent['patterns'].append('detailed ' + pattern)
            
            # Enhance table-related responses
            if intent['tag'] == 'html_tables':
                intent['responses'] = [
                    "An HTML table is defined with the <table> tag. Here's a detailed breakdown:\n\n"
                    "• <table> - Defines the table\n"
                    "• <tr> - Table row\n"
                    "• <th> - Table header cell (bold, centered)\n"
                    "• <td> - Table data cell\n"
                    "• <thead> - Groups header content\n"
                    "• <tbody> - Groups body content\n"
                    "• <tfoot> - Groups footer content\n\n"
                    "Example:\n"
                    "<table border='1'>\n"
                    "  <thead>\n"
                    "    <tr>\n"
                    "      <th>Name</th>\n"
                    "      <th>Age</th>\n"
                    "    </tr>\n"
                    "  </thead>\n"
                    "  <tbody>\n"
                    "    <tr>\n"
                    "      <td>John</td>\n"
                    "      <td>25</td>\n"
                    "    </tr>\n"
                    "  </tbody>\n"
                    "</table>"
                ]
            
            # Enhance table advanced responses
            if intent['tag'] == 'html_table_advanced':
                intent['patterns'].extend([
                    'explain table tags in detail',
                    'table structure in detail',
                    'detailed table explanation'
                ])
        
        # Save enhanced dataset
        with open(dataset_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        print(f"Enhanced {dataset_path}")
    except FileNotFoundError:
        print(f"Skipping {dataset_path} - not found")

# Create a new intent for "more detail" requests
detail_intent = {
    "tag": "request_more_detail",
    "patterns": [
        "explain in detail",
        "more detail",
        "give me more detail",
        "explain more",
        "tell me more",
        "can you elaborate",
        "elaborate on that",
        "more information",
        "in depth explanation"
    ],
    "responses": [
        "I'll provide more details. Could you specify which aspect you'd like me to explain further? For example, you can ask about specific attributes, usage examples, or best practices."
    ]
}

# Add to html_intents.json
try:
    with open('data/html_intents.json', 'r') as f:
        data = json.load(f)
    
    # Check if already exists
    if not any(i['tag'] == 'request_more_detail' for i in data['intents']):
        data['intents'].append(detail_intent)
        
        with open('data/html_intents.json', 'w') as f:
            json.dump(data, f, indent=4)
        print("Added detail request intent")
except Exception as e:
    print(f"Error adding detail intent: {e}")

print("\nEnhancement complete!")
