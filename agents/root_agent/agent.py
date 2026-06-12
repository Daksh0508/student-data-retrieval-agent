import os
import sys
from google.adk.agents import SequentialAgent

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from utils.file_loader import load_instructions_file
from agents.data_loader.agent import data_loader_agent
from agents.data_reviewer.agent import data_reviewer_agent
from agents.data_presenter.agent import data_presenter_agent

root_agent = SequentialAgent(
    name="root_agent",
    sub_agents=[data_loader_agent, data_reviewer_agent, data_presenter_agent],
    description=load_instructions_file("root_agent/description.txt"),
)