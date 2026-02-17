### 🔐Password Complexity Checker



A Python-based **Password Complexity Checker** developed as part of the internship task in cybersecurity.



##### **📌Project Overview**



Password-based authentication is the most commonly used method of identity verification. Weak passwords may lead to:

* Brute Force Attacks
* Dictionary Attacks
* Password Theft



This project is designed to create a simple password validation system that will check the password's complexity based on length and character variation.



##### **🎯 Project Objectives**



* Perform password strength assessment
* Provide a numerical score from 0-6
* Determine the security level from WEAK to ULTRA SECURE
* Provide feedback



##### **🛠️ Technology Stack**



* **Programming Language:** Python 3
* **Libraries:** re – Regular Expressions



No other dependencies are required.



##### **⚙️ Evaluation Criteria**



###### Length Criteria

**Length**			**Score**
12+ characters		+2
8–11 characters		+1
Less than 8		 0



Length is considered the most important factor in password evaluation.



##### **Character Complexity Criteria**



Each of the following will add +1:

* At least one uppercase letter
* At least one lowercase letter
* At least one digit
* At least one special character



Example:
re.search(r"\[A-Z]", password)



##### **🔎 Scoring System**



###### Maximum Score: 6

**Score Range**	**Rating**

0–1		WEAK

2–3		FAIR

4–5		STRONG

6		ULTRA SECURE



##### 💡 Example



Input:
Enter your password: Password1

Output:
Final Rating: STRONG
Total Points: 4/6



Suggestions:
\[-] Use a special character (#, $, %).



##### ⚠️ Limitations



This tool cannot:

* Detect common passwords
* Compute entropy
* Compute crack time
* Detect sequential patterns
* Perform password hashing



It is a rule-based validation program designed for learning and demonstration purposes.

