import pyautogui

def take_screenshot_tool():
    """Takes a screenshot of the current screen and saves it as 'media/screenshot.png'."""
    try:
        pyautogui.screenshot('/home/shakhob/Desktop/ai agents/10a/tools/media/screenshot.png')
        return "Screenshot taken and saved as 'media/screenshot.png'"
    except Exception as e:
        return f"An error occurred while taking the screenshot: {str(e)}"
    
