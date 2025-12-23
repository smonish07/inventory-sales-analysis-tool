# Automated Inventory and Sales Analysis Tool

## Overview
This project is a Python-based command-line application designed to help small retail businesses analyze their sales data and gain inventory insights. The tool automates sales calculations, identifies top-selling and low-stock items, and presents a visual summary for quick decision-making.

---

## Problem Statement
Small retail shops often track daily sales manually using notebooks or spreadsheets. This process is time-consuming, error-prone, and makes it difficult to quickly understand sales trends or inventory requirements. There is a need for a simple, lightweight tool that converts raw sales data into meaningful business insights.

---

## Solution Description
The system reads sales data from a CSV file and processes it using Python to provide:
- Total sales value
- Item-wise sales summary
- Low-stock alerts
- Visual representation of top-selling items

A menu-driven Command Line Interface (CLI) is used to ensure ease of use for non-technical users while keeping the system lightweight and offline-capable.

---

## Input
1. **Sales Data File**  
   - Format: CSV  
   - File: `data/sales_data.csv`  
   - Columns: `date, item, quantity, price`

2. **User Input**  
   - Menu-based numeric input through the terminal

---

## Output
- Total sales amount displayed in the terminal
- Item-wise sales summary
- Low-stock item alerts
- Bar chart visualization of top-selling items using matplotlib

---

## Technologies Used
- Python 3.14.2
- CSV module
- Matplotlib
- Git (Version Control)

---

## Project Structure

inventory_tool/
├── data/
│   └── sales_data.csv
├── src/
│   └── inventory_tool.py
├── docs/
├── README.md
└── requirements.txt

---

## How to Run

1. Make sure Python 3.x is installed on the system.
2. Download or clone the project and open the `inventory_tool` folder.
3. Open a terminal in the project root directory (the folder that contains `data/` and `src/`).
4. Install the required dependencies using:
   ```
   python -m pip install -r requirements.txt
   ```
5. Run the application using:
   ```
   python src/inventory_tool.py
   ```
6. A menu will appear in the terminal. Enter the option number to view sales analysis, inventory summaries, or visual charts.
7. Select the exit option to close the program.

### Note
The application runs completely offline and reads sales data directly from a CSV file, making it lightweight and easy to use without any database or internet connection.

---

## Business Impact
- Reduces manual sales calculation time by approximately 40–60%  
- Minimizes calculation errors  
- Helps shop owners make better inventory restocking decisions  
- Provides quick visual insights into sales performance

---

## Future Enhancements
- Web-based interface for multi-user access  
- Database integration for large datasets  
- Automated report export (PDF/CSV)  
- Support for multi-store inventory tracking

---

## Author
Monish S