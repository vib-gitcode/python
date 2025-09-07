import transformers
from transformers import pipeline

# This tells transformers to use a GPU if available (highly recommended)
device = "cuda" if torch.cuda.is_available() else "cpu"

# Create a text-generation pipeline with Google's Gemma 2 model.
# The model will be downloaded from Hugging Face the first time you run this.
# Note: Using the bfloat16 torch_dtype saves memory.
pipe = pipeline(
    "text-generation",
    model="google/gemma-2-9b-it", # "it" stands for Instruction-Tuned
    model_kwargs={"torch_dtype": torch.bfloat16},
    device=device,
)

# Your prompt
prompt = "Explain the difference between a programming language and a scripting language."

# Create the message format that the instruction-tuned model expects
messages = [
    {
        "role": "user",
        "content": prompt,
    },
]

# Generate the response
# The max_new_tokens parameter controls the length of the output.
outputs = pipe(
    messages,
    max_new_tokens=512, 
)

# Print the generated text
print(outputs[0]["generated_text"][-1]["content"])
