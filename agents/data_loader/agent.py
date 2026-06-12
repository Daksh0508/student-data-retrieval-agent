import os
import sys

from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.fetch_student import fetch_student_record
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from utils.file_loader import load_instructions_file
data_loader_agent = LlmAgent(
    name="data_loader_agent",
    model="gemini-flash-latest",
    description=load_instructions_file("data_loader/description.txt"),
    instruction=load_instructions_file("data_loader/instructions.txt"),
    tools=[FunctionTool(fetch_student_record)]
)