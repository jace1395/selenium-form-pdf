from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import base64
import os
import time

# Define the folder to save files
save_dir = r"C:\Users\Jace\Desktop\selenium-form-pdf"
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# Chrome Options
chrome_options = Options()
# Removing --headless for now so you can see it working and log in manually
# chrome_options.add_argument("--headless")

driver = webdriver.Chrome(options=chrome_options)

url = "Enter_URL_HERE"  # Replace with the actual URL of the form you want to print

driver.get(url)
print("Please log in if prompted. Waiting for you to press Enter...")
input("Once the page is fully loaded and you see your answers, press Enter here:")

# Give it a second to stabilize
time.sleep(2)

# Execute Print to PDF
result = driver.execute_cdp_cmd(
    "Page.printToPDF",
    {
        "printBackground": True,
        "format": "A4",
        "displayHeaderFooter": False,
        "printBackground": True,
    },
)

# Save the file
file_path = os.path.join(
    save_dir, "Enter_File_Name.pdf"
)  # Replace with your desired file name
with open(file_path, "wb") as f:
    f.write(base64.b64decode(result["data"]))

print(f"File saved successfully at: {file_path}")
driver.quit()
