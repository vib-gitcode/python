import vertexai
from vertexai.generative_models import GenerativeModel

# --- NO API KEY NEEDED HERE ---

# Initialize the Vertex AI library.
# Provide your project ID and location.
vertexai.init(project="your-gcp-project-id", location="us-central1")

# Load the Gemini 1.5 Flash model
model = GenerativeModel(model_name="gemini-1.5-flash-001")

# The prompt for the model
prompt = "What are the most interesting recent discoveries from the James Webb Space Telescope?"

# Generate the content
response = model.generate_content(prompt)

# Print the generated text
print(response.text)
