import requests
import json
import random

def generate_llama_story(text):
    # This is the system prompt we discussed
    system_prompt = (
        "You are a fictional scenario generator for a math textbook. "
        "I will provide you with specific mathematical constants"
        "DO NOT use latex formatting"
        
    )
    
    # The parameters from your RatioProportion class
    user_input = (
        prose(params['item'], params['unit'], params['qty1'], params['price1'], params['qty2']),
        f"Qty2: {params['qty2']}, P2: {params['price2']}, Rate: {params['ur_num']}/{params['ur_den']}"
        
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1:8b",
            "prompt": f"{system_prompt}\n\nInput: {text}",
            "stream": False # Set to False so it returns the whole text at once
        }
    )
    
    return response.json()['response']

def prose(item, unit, qty1, p1, qty2):
    # A list of "Vibes" or "Personas" for Llama
    prompts = [
        f"Act as a professional warehouse manager. Explain that {qty1} {item} cost {p1} {unit}, and calculate the quote for {qty2} {item} for a client.",
        f"Act as a primary school math teacher. Use a story about {qty1} {item} costing {p1} {unit} to teach students how to find the price of {qty2} {item}.",
        f"Act as a data analyst. Document the proportional relationship where {qty1} {item} equals {p1} {unit}, and project the cost for {qty2} {item}.",
        f"Write a casual conversation between a shopkeeper and a customer. The shopkeeper mentions {qty1} {item} cost {p1} {unit}. The customer asks for {qty2} {item}.",
        f"Write a formal scientific report. In a controlled environment, {qty1} {item} required {p1} {unit} of resources. Extrapolate this for {qty2} {item}."
    ]
    # Return a random prompt to be sent to generate_llama_story
    return random.choice(prompts)

def run_batch_generation(text, output_file="out.txt"):
    print(f"--- Starting generation---")
    
    with open(output_file, "a", encoding="utf-8") as f:

        # 1. Generate the story from local Llama
        story = generate_llama_story(text)
        
        # 2. Clean up any accidental leading/trailing whitespace
        clean_story = story.strip().replace("\n", " ")
        
        # 3. Write to text file with the special separator
        f.write(clean_story + "\n<|endoftext|>\n")
        
    #     # Progress logging
    #     if (i + 1) % 10 == 0:
    #         print(f"Progress: {i + 1}/{len(all_params_list)} samples completed.")
        
    # except requests.exceptions.ConnectionError:
    #     print("Error: Ollama connection lost. Make sure 'ollama serve' is running.")
    #     break
    # except Exception as e:
    #     print(f"Skipping sample {i} due to error: {e}")
    #     continue

    print(f"--- Finished! Data saved to {output_file} ---")

# Assuming you have your RatioProportion class instance called 'op'
# and you generated data with: result = op.generate()

# Example parameters based on your RatioProportion logic
params = {
    "item": "steel",
    "unit": "kg",
    "qty1": 5,
    "price1": "6.25",
    "qty2": 15,
    "price2": "18.75",
    "ur_num": 5,
    "ur_den": 4
}

def prose_addition(a, b) -> str:
    # 1. Define the "Mission"
    mission = (
        f"Generate a brief, clear explanation for the addition of {a} and {b}. "
        f"The goal is to show that {a} + {b} = {a+b}. "
    )

    # 2. Define the "Logic Style" (Personas)
    styles = [
        "Use a straightforward, professional tone.",
        "Include an inverse verification step (subtraction) to prove the result.",
        "Explain it like a helpful math tutor focusing on the sum.",
        "Frame it as a quick accounting check for a small business.",
        "Write it as a concise proof of a total."
    ]

    # 3. Define the "Strict Constraints"
    constraints = (
        "CRITICAL: You must use the numbers provided. "
        "Do not change the values. Output ONLY the explanation. "
        "Keep the text under 3 sentences."
    )

    selected_style = random.choice(styles)
    
    # This is the string you will send to your generate_llama_story function
    return f"{mission}\nStyle: {selected_style}\n{constraints}"

run_batch_generation(prose_addition(random.randint(10, 9_999), random.randint(10, 9_999)))