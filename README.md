# Fake News Generator

This is a simple Python script that generates fictional, click-bait news headlines by randomly combining subjects, actions, and places across three main categories.  

## ✨ Features

Three Headline Categories: Generate content for Politics 🏛️, Sports 🏆, and Celebrity Gossip 🎤.

Simple Logic: Uses basic Python data structures (list and dict) and the random module to combine pre-defined subjects, actions, and places.

Interactive CLI: Allows the user to continue generating headlines for different categories.

PDF Report: Offers the option to save all generated headlines to a structured PDF file using the fpdf library.

### 🛠️ Prerequisites
You need Python 3.12 and the fpdf library installed.

To install the necessary library:

Bash

pip install fpdf
🚀 How to Run
Save the code as a Python file (e.g., generate_news.py).

Run the script from your terminal:

Bash

python generate_news.py
The program will initially generate a random political headline.

You will be prompted to either continue generating headlines (and choose a category) or stop.

If you choose to stop, you will be asked if you want to save the history to a PDF file.

### 📂 Output
If you choose to save the history, a file named My_Fake_News.pdf will be created in the same directory as the script, containing all the headlines generated during that session.