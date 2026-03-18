from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# Load the model (first time it will download from HuggingFace)
MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"  # You can switch to another if needed

print("⏳ Loading local model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="auto",  # Automatically uses GPU if available
)

# Create a pipeline for text generation
generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

def generate_response(error_text: str) -> str:
    prompt = f"""
You are an AI assistant specialized in explaining C# error messages.

Explain the following error in simple terms and suggest how to fix it:

Here is the user's input:
\"\"\"
{error_text}
\"\"\"

Respond with only helpful explanation and actionable suggestions. Do not make up random generic fixes.
"""
    output = generator(
        prompt,
        max_new_tokens=300,
        do_sample=True,
        temperature=0.7,
        top_k=40,
        top_p=0.95
    )

    return output[0]["generated_text"].replace(prompt, "").strip()