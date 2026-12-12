# Python Email Campaign Automation

## 📌 Project Overview

Python Email Campaign Automation is a simple automation tool developed using Python to generate personalized email campaigns for multiple recipients.

The application uses recipient information to create customized email content, preview emails before sending, and generate campaign reports. It helps simplify bulk email preparation while reducing repetitive manual work.

## ✨ Features

- **Personalized Emails:** Generates customized emails for individual recipients.
- **CSV Integration:** Reads recipient information from CSV files.
- **Email Preview:** Displays generated emails before sending.
- **Campaign Reporting:** Generates a CSV report containing campaign execution details.
- **Automation:** Processes multiple recipients automatically.
- **Error Handling:** Handles processing errors during campaign execution.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- File Handling
- String Formatting

## 📂 Project Structure

```text
python-email-campaign/
│
├── main.py
├── recipients.csv
├── campaign_report.csv
├── .gitignore
└── README.md
```

*Note: Adjust the filenames above to match your actual project structure.*

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/athulwilson12/python-email-campaign.git
```

**2. Navigate to the project directory**

```bash
cd python-email-campaign
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows:

```bash
.venv\Scripts\activate
```

**5. Run the application**

```bash
python main.py
```

## 📊 Output

The application processes the recipient list and generates personalized email previews.

It also generates a campaign report containing execution details.

Example:

```text
===================================
          CAMPAIGN REPORT
===================================
Total Recipients : 21
Emails Previewed : 21
No emails were sent.
Report Saved: campaign_report.csv
===================================
```

## 🎯 Project Objective

The main objective of this project is to demonstrate Python programming concepts through a practical automation application, including CSV data processing, file handling, dynamic content generation, and report generation.

## 👨‍💻 Author

**Athul Wilson**

MCA Student | Python Developer

GitHub: https://github.com/athulwilson12
