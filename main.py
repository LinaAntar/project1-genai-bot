# main.py
from processor import clean_input, get_response

print("System initialized. Type 'exit' to shut down.")

while True:
    # Capture raw feed
    raw_text = input("You: ")
    
    # Process through the logic skeleton layer
    clean_text = clean_input(raw_text)
    
    # Check for deterministic exit commands
    if clean_text in ['exit', 'bye']:
        print("Bot:", get_response("bye"))
        break
        
    # Match intent and generate output response
    reply = get_response(clean_text)
    print("Bot:", reply)