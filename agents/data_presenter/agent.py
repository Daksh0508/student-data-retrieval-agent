import os
import sys

from google.adk.agents import LlmAgent

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from utils.file_loader import load_instructions_file
data_presenter_agent = LlmAgent(
    name="data_presenter_agent",
    model="gemini-flash-latest",
    description=load_instructions_file("data_presenter/description.txt"),
    instruction=load_instructions_file("data_presenter/instructions.txt"),
    tools=[]
)