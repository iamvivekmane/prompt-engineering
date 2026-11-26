import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)



# Principle 1
# Write clear and specific instructions


# Tactic 1: Use delimiters
# Triple quotes: """
# Triple backticks: ```
# Triple dashes: ---
# Angle brackets: < >
# XML tags: <tag> </tag>
# text = f"""
# Elon Reeve Musk is an industrialist who is the chief executive officer and largest shareholder of Tesla and SpaceX. He has been the wealthiest person in the world since 2025, becoming the only trillionaire in history in 2026; as of November 2026, Forbes estimates his net worth to be $849.7 billion
# """
# prompt = f"""
# Summarize the text delimited by triple backticks \ 
# into a single sentence.
# ```{text}```
# """


# Tactic 2: Ask for structured output
# HTML and JSON
# prompt = f"""
# Generate a list of three made-up book titles along \ 
# with their authors and genres. 
# Provide them in JSON format without the work JSON with the following keys: 
# book_id, title, author, genre.
# """



# Tactic 3 : Check wheather condition is satisfied
# Check assumptions required to do the task
# it will return the steps
# text_1 = f"""
# Making a cup of tea is easy! First, you need to get some \ 
# water boiling. While that's happening, \ 
# grab a cup and put a tea bag in it. Once the water is \ 
# hot enough, just pour it over the tea bag. \ 
# Let it sit for a bit so the tea can steep. After a \ 
# few minutes, take out the tea bag. If you \ 
# like, you can add some sugar or milk to taste. \ 
# And that's it! You've got yourself a delicious \ 
# cup of tea to enjoy.
# """

# it will return no steps provided
# text_1 = f"""
# The sun is shining brightly today, and the birds are \
# singing. It's a beautiful day to go for a \ 
# walk in the park. The flowers are blooming, and the \ 
# trees are swaying gently in the breeze. People \ 
# are out and about, enjoying the lovely weather. \ 
# Some are having picnics, while others are playing \ 
# games or simply relaxing on the grass. It's a \ 
# perfect day to spend time outdoors and appreciate the \ 
# beauty of nature.
# """
# prompt = f"""
# You will be provided with text delimited by triple quotes. 
# If it contains a sequence of instructions, \ 
# re-write those instructions in the following format:
# Step 1 - ...
# Step 2 - …
# …
# Step N - …
# If the text does not contain a sequence of instructions, \ 
# then simply write \"No steps provided.\"
# \"\"\"{text_1}\"\"\"
# """


# Tactic 4: few shot prompting
# Give successful example of completing the tasks
# Then ask model to perform the task
# prompt = f"""
# Your task is to answer in a consistent style. without using forward slashes

# <child>: Teach me about patience.

# <grandparent>: The river that carves the deepest  
# valley flows from a modest spring; the 
# grandest symphony originates from a single note; 
# the most intricate tapestry begins with a solitary thread.

# <child>: Teach me about happiness.
# """



def get_completion(prompt, model="inclusionai/ling-3.2-flash:free"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,  
    )
    return response.choices[0].message.content
print(get_completion(prompt))