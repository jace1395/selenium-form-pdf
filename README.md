# selenium-form-pdf
A Python-based automation tool that uses Selenium and Chrome DevTools Protocol to scrape Google Form "View Score" pages and convert them into organized PDF documents for academic record-keeping.

## Features
Automated Navigation: Iterates through a provided list of Google Form result URLs.

Manual Authentication: Allows for seamless login via your own browser session before capture.

High-Fidelity PDF Generation: Uses Chrome's internal rendering engine to generate clean PDF files.

Batch Processing: Easily archive multiple assessments in one execution.

## Requirements
To run this project, you will need to have Python installed along with the selenium library.

Install the dependency via terminal:

Bash
pip install selenium
Installation
Clone this repository:

Bash
git clone [https://github.com/jace1395/selenium-form-pdf.git](https://github.com/jace1395/selenium-form-pdf/)
Navigate to the project directory.

Ensure you have the latest version of Google Chrome installed.

## Usage
Open main.py and update the form_links list with your specific assessment URLs.

Update the save_dir variable to your preferred local folder path.

Run the script:

Bash
python main.py
A browser window will open. Log in to your Google account if prompted.

Once your score page is visible and fully loaded, press the Enter key in your terminal to trigger the PDF generation.

## Disclaimer
This tool is intended for personal backup and educational record-keeping purposes. Please ensure you comply with the Terms of Service of the platforms you are interacting with.
