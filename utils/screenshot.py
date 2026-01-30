import os
from datetime import datetime

def take_screenshot(driver, name):
    os.makedirs("screenshots", exist_ok=True)
    file_path = f"screenshots/{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    driver.save_screenshot(file_path)
    return file_path
