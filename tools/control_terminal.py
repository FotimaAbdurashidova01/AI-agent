import subprocess

def control_terminal_tool(command: str) -> str:
    """Executes a terminal command and returns the output."""
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"An error occurred while executing the command: {e.stderr}"