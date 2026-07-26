Ethnicity Guesser
Guesses a person's likely ethnic background / ancestry appearance
from a photo using Google's Gemini 3.1 Flash-Lite AI model.

How to run it:
python ethnicity_guesser.py my_photo.jpg

Reality check: "Ethnicity" is not something a photo can reliably tell.
Appearance, lighting, makeup, angle, mixed ancestry, and individual
variation make this extremely error-prone. Models also carry biases.
This is a fun, rough, often-wrong toy — never use it for anything
serious, identification, or decisions about real people. Self-identified
ethnicity is what actually matters.
"""

import sys
from google import genai

1. Connect to the AI.
Your secret key is read from an environment variable named GEMINI_API_KEY,
so you never have to paste it into this file.
client = genai.Client()

2. Read the photo filename you typed after the script name.
if len(sys.argv) < 2:
print("Please tell me which photo to look at, like this:")
print(" python ethnicity_guesser.py my_photo.jpg")
sys.exit(1)

image_path = sys.argv[1]

3. Send the photo to the AI.
photo = client.files.upload(file=image_path)

4. Ask the model to make a careful, hedged guess.
prompt = (
"Look at the person in this photo and give your best guess about "
"their likely ethnic background or ancestry based purely on visual appearance. "
"Be humble: this is inherently uncertain. "
"Reply in this exact structure:\n"
"1. Top guess (or top 2-3 possibilities) with rough confidence (low/medium/high).\n"
"2. One short paragraph of reasoning (features you noticed, caveats about lighting/angle/mixed ancestry).\n"
"3. Clear disclaimer that this is only a visual guess and may be completely wrong.\n"
"If you cannot clearly see a person's face or the image is unsuitable, say so instead of guessing."
)

response = client.models.generate_content(
model="gemini-3.1-flash-lite",
contents=[photo, prompt],
)

5. Show the answer.
print(response.text)


### How to use it
1. Save the code as `ethnicity_guesser.py`.
2. Make sure you have the Google GenAI library installed:
   ```bash
   pip install google-genai

Set your API key (get one from Google AI Studio):
bash
export GEMINI_API_KEY="your_key_here"   # Linux/macOS
# or on Windows: set GEMINI_API_KEY=your_key_here

Run it:
bash
python ethnicity_guesser.py path/to/photo.jpg

