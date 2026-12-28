🔐 Python Secret Scanner

A simple Python-based cybersecurity tool that scans files and directories to identify potentially exposed sensitive information, such as API keys, passwords, access tokens, and private keys.

📌 About the Project

This project started from a small problem I personally experienced.

While developing a project with the help of AI, I noticed that an API key was exposed in the AI-generated code.

I realized that this small mistake could cause a major security issue if it went unnoticed before publishing the project.

This experience inspired me to develop a simple tool that can detect potentially exposed secrets in source code and files.

🎯 Project Objective

To help developers identify accidentally exposed sensitive information before publishing their projects.

✨ Features

The scanner checks for:

- AWS Access Keys
- GitHub Tokens
- Generic API Keys
- Hardcoded Passwords
- Private Keys
- JWT Tokens

Additional functionality:

- Recursive folder scanning
- Line-by-line file scanning
- Pattern matching using Regular Expressions
- Displays file path and line number
- Reports total findings

🛠️ Technologies Used

- Python – Main programming language
- os module – Directory and file traversal
- re module – Regular Expression pattern matching
- sys module – Command-line arguments

⚙️ How It Works

1. The user provides a folder path.
2. The program scans the folder and its subfolders.
3. Files are read line by line.
4. Regular Expressions check for predefined secret patterns.
5. Potential secrets are identified.
6. The scanner displays the file path, line number, and secret category.

🚀 How to Run

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder

cd Python-Secret-Scanner

Step 3: Run the program

python secret_scanner.py .

To scan a specific directory:

python secret_scanner.py "path/to/your/folder"

📊 Sample Output

[FOUND] AWS Access Key -> ./config.py:12
[FOUND] Password -> ./database.py:8
[FOUND] JWT -> ./auth.py:25

Total findings: 3

The output above is an illustrative example.

📅 Four-Day Development Journey

Day| Work
Day 1| Identified the cybersecurity problem through a real-world experience.
Day 2| Researched detection methods and planned the solution.
Day 3| Developed the Python Secret Scanner.
Day 4| Tested the program using multiple sample test cases.

🔮 Future Improvements

- Generate CSV reports.
- Add a graphical user interface.
- Improve secret detection accuracy.
- Exclude unnecessary folders such as ".git" and "node_modules".
- Support more secret patterns.
- Add better false-positive handling.

⚠️ Limitations

- Uses predefined patterns to identify potential secrets.
- May produce false positives.
- Cannot guarantee detection of every type of secret.
- Does not automatically revoke or remove exposed credentials.

🎓 What I Learned

- Python file handling.
- Regular Expressions.
- Recursive directory scanning.
- Basic cybersecurity concepts.
- Identifying and solving real-world problems.
- Testing and debugging Python applications.

👨‍💻 Developer

Developed as a beginner-level cybersecurity project to explore practical security problems and Python programming.

📜 Disclaimer

This project is intended for educational and defensive security purposes. Use it only on files and directories you are authorized to scan.

---

If you find this project useful, feel free to star the repository!
