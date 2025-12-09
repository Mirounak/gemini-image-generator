import os
import google.generativeai as genai
from PIL import Image
import base64
from io import BytesIO

API_KEY = os.getenv("GEMINI_API_KEY")  

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash-exp-image-generation")  

response = model.generate_content("Generate a futuristic sci-fi city with flying cars and neon lights.")

print(response)

if response.candidates:
    for part in response.candidates[0].content.parts:
        if hasattr(part, "inline_data") and part.inline_data:
            image_data = base64.b64decode(part.inline_data.data)
            image = Image.open(BytesIO(image_data))
            image.save("generated_image.png")
            print("✅ Image saved successfully as generated_image.png")
        else:
            print("❌ No image found in response")
else:
    print("❌ No valid response from model")
