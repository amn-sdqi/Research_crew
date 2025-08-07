#!/usr/bin/env python

import warnings
from latest_ai_development.crew import Research_agent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    inputs = {"query": "Example Prompt Template", "file_path": "Demo.pdf"}
    
    Research_agent().crew().kickoff(inputs=inputs)
    


