# Python Programming for Security – CCA II

F. Y. M. Sc. (Cyber Security) Semester I | 2026–27

Indira University, Pune

Below are detailed, assignment-ready answers to all 15 questions from your uploaded CCA II assignment. The answers include theoretical explanations, Python code examples, expected outputs, security applications, and important points.

The examples are based on Python programming for cybersecurity, including log analysis, suspicious IP detection, secure file handling, input validation, database security, and security testing.

## Q1. Demonstrate the use of Python functions, arguments, and return values with a suitable security-related example.

### Answer:

A function in Python is a reusable block of code designed to perform a specific task. Functions help divide large programs into smaller, manageable parts, making programs easier to understand, maintain, test, and debug.

In cybersecurity, functions are commonly used for tasks such as:

- Validating user credentials.
- Detecting suspicious IP addresses.
- Checking password strength.
- Analyzing security logs.
- Identifying unauthorized access attempts.

1. Functions

A function is defined using the `def` keyword, followed by the function name and parentheses.

2. Arguments

Arguments are values passed to a function when it is called. They allow a function to work with different inputs.

3. Return Values

The `return` statement sends the result of a function back to the calling program. This result can be stored in a variable or used in another operation.

### Python Program: Detecting Suspicious IP Addresses

```plaintext
# Function to check suspicious IP addressesdef check_ip(ip_address, suspicious_ips):    if ip_address in suspicious_ips:        return "Suspicious IP Detected"    else:        return "IP Address is Safe"# List of suspicious IP addressesblacklist = ["192.168.1.100", "10.0.0.50", "172.16.0.25"]# Calling the function with argumentsip = "192.168.1.100"result = check_ip(ip, blacklist)# Displaying the returned valueprint("IP Address:", ip)print("Security Status:", result)

```

Output:

```plaintext
IP Address: 192.168.1.100
Security Status: Suspicious IP Detected

```

### Explanation:

1. `check_ip()` is a user-defined function.
2. `ip_address` and `suspicious_ips` are function parameters.
3. The IP address and blacklist are passed as arguments.
4. The function checks whether the IP address exists in the blacklist.
5. The `return` statement sends the security status back to the main program.
6. The result is stored in the `result` variable and displayed.

Security Application:

This approach can be used in intrusion detection systems, firewalls, and network monitoring applications to identify suspicious IP addresses. In a real security system, IP reputation and threat intelligence should also be considered because an IP address appearing in a list does not necessarily prove malicious activity.

## Q2. Explain how lists, sets, and dictionaries can be applied to store and process suspicious IP addresses.

### Answer:

Python provides different data structures to store, organize, and process information. Lists, sets, and dictionaries are particularly useful in cybersecurity applications for managing suspicious IP addresses.

### 1. Lists

A list is an ordered and mutable collection that allows duplicate values.

Applications:

- Storing suspicious IP addresses.
- Maintaining a sequence of IP addresses from log files.
- Recording repeated login attempts from the same IP address.

Example:

```plaintext
suspicious_ips = [    "192.168.1.100",    "10.0.0.50",    "192.168.1.100",    "172.16.0.25"]print("Suspicious IP Addresses:")for ip in suspicious_ips:    print(ip)

```

Output:

```plaintext
Suspicious IP Addresses:
192.168.1.100
10.0.0.50
192.168.1.100
172.16.0.25

```

Here, the duplicate IP address is stored twice because lists allow duplicate values.

### 2. Sets

A set is an unordered collection of unique elements. It automatically removes duplicate values.

Applications:

- Removing duplicate suspicious IP addresses.
- Quickly checking whether an IP exists in a blacklist.
- Finding common IP addresses between two threat intelligence sources.

Example:

```plaintext
suspicious_ips = {    "192.168.1.100",    "10.0.0.50",    "192.168.1.100",    "172.16.0.25"}print("Unique Suspicious IPs:")for ip in suspicious_ips:    print(ip)print("Is IP suspicious?",      "10.0.0.50" in suspicious_ips)

```

Output:

```plaintext
Unique Suspicious IPs:
192.168.1.100
10.0.0.50
172.16.0.25

Is IP suspicious? True

```

### 3. Dictionaries

A dictionary stores information in key-value pairs. Each key is unique and is used to access its corresponding value.

Applications:

- Storing IP addresses with their number of failed login attempts.
- Maintaining IP reputation scores.
- Recording attack types and timestamps.
- Tracking suspicious activities.

Example:

```plaintext
ip_activity = {    "192.168.1.100": 15,    "10.0.0.50": 8,    "172.16.0.25": 20}for ip, attempts in ip_activity.items():    print(ip, "Failed Attempts:", attempts)    if attempts > 10:        print("Warning: Suspicious Activity Detected")

```

Output:

```plaintext
192.168.1.100 Failed Attempts: 15
Warning: Suspicious Activity Detected

10.0.0.50 Failed Attempts: 8

172.16.0.25 Failed Attempts: 20
Warning: Suspicious Activity Detected

```

### Comparison of Data Structures

<table>
  <tr><th>Feature</th><th>List</th><th>Set</th><th>Dictionary</th></tr>
  <tr><td>Storage</td><td>Elements</td><td>Unique elements</td><td>Key-value pairs</td></tr>
  <tr><td>Duplicates</td><td>Allowed</td><td>Not allowed</td><td>Keys are unique</td></tr>
  <tr><td>Order</td><td>Preserves insertion order</td><td>No guaranteed order</td><td>Preserves insertion order</td></tr>
  <tr><td>Access</td><td>By index</td><td>Membership checking</td><td>By key</td></tr>
  <tr><td>Security use</td><td>Store IP logs</td><td>Remove duplicate IPs</td><td>Track IP activities</td></tr>
</table>

Conclusion:

Lists, sets, and dictionaries provide different ways to manage suspicious IP addresses. Lists preserve the original sequence of events, sets eliminate duplicate IPs, and dictionaries maintain additional information about each IP address. Together, they are useful for building security monitoring and intrusion detection applications.

## Q3. Illustrate how regular expressions can be used to validate usernames or email addresses.

### Answer:

Regular expressions (Regex) are patterns used to search, match, and validate strings. Python provides the built-in `re`module to work with regular expressions.

In cybersecurity, regular expressions are used to:

- Validate usernames and email addresses.
- Detect suspicious patterns in input.
- Identify credit card-like patterns in text.
- Search security logs for specific keywords.
- Prevent invalid input from entering an application.

### Important Regex Functions

<table>
  <tr><th>Function</th><th>Description</th></tr>
  <tr><td>re.match()</td><td>Checks for a match at the beginning of a string.</td></tr>
  <tr><td>re.search()</td><td>Searches for a match anywhere in a string.</td></tr>
  <tr><td>re.fullmatch()</td><td>Checks whether the entire string matches a pattern.</td></tr>
  <tr><td>re.findall()</td><td>Returns all matching occurrences.</td></tr>
  <tr><td>re.sub()</td><td>Replaces matching text.</td></tr>
</table>

### 1. Username Validation

A username can be validated using the following conditions:

- It must contain 5–15 characters.
- It can contain letters and numbers.
- It can contain underscores.
- It cannot contain spaces or special symbols.

Python Program:

```plaintext
import redef validate_username(username):    pattern = r'^[A-Za-z0-9_]{5,15}$'    if re.fullmatch(pattern, username):        return "Valid Username"    else:        return "Invalid Username"username = "Jayesh_123"print(validate_username(username))

```

Output:

```plaintext
Valid Username

```

### Explanation of Regex Pattern

<table>
  <tr><th>Pattern</th><th>Meaning</th></tr>
  <tr><td>^</td><td>Beginning of the string</td></tr>
  <tr><td>[A-Za-z]</td><td>Uppercase and lowercase letters</td></tr>
  <tr><td>0-9</td><td>Numbers</td></tr>
  <tr><td>_</td><td>Underscore character</td></tr>
  <tr><td>{5,15}</td><td>Length must be between 5 and 15 characters</td></tr>
  <tr><td>$</td><td>End of the string</td></tr>
</table>

### 2. Email Validation

An email address generally follows the format:

`username@domain.extension`

Example: `jayesh@gmail.com`

Python Program:

```plaintext
import redef validate_email(email):    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'    if re.fullmatch(pattern, email):        return "Valid Email Address"    else:        return "Invalid Email Address"email = "jayesh@gmail.com"print(validate_email(email))

```

Output:

```plaintext
Valid Email Address

```

### Explanation of Email Regex

<table>
  <tr><th>Pattern</th><th>Meaning</th></tr>
  <tr><td>^</td><td>Beginning of the string</td></tr>
  <tr><td>[A-Za-z0-9._%+-]+</td><td>Username portion</td></tr>
  <tr><td>@</td><td>Separates username and domain</td></tr>
  <tr><td>[A-Za-z0-9.-]+</td><td>Domain name</td></tr>
  <tr><td>\.</td><td>Matches a dot</td></tr>
  <tr><td>[A-Za-z]{2,}</td><td>Extension containing at least two letters</td></tr>
  <tr><td>$</td><td>End of the string</td></tr>
</table>

Security Application:

Regex-based validation helps prevent malformed input from entering applications. It can reduce input-related errors and help enforce username policies. However, regex validation alone does not prevent SQL injection or XSS attacks. Additional security controls, such as parameterized queries and output encoding, are required.

## Q4. Explain the application of try, except, else, and finally and explain how it will be used in secure file handling.

### Answer:

Python provides exception handling to manage runtime errors without unexpectedly terminating a program.

Exception handling is important in cybersecurity because security applications frequently process files, logs, user input, and network data. Errors must be handled safely to prevent information leakage and unexpected application behavior.

Python uses four important keywords:

### 1. try

The `try` block contains code that may generate an exception.

### 2. except

The `except` block handles an exception if an error occurs in the `try` block.

### 3. else

The `else` block executes only when no exception occurs in the `try` block.

### 4. finally

The `finally` block always executes, whether an exception occurs or not. It is commonly used for cleanup operations.

### Python Program: Secure File Handling

```plaintext
file = Nonetry:    # Opening a security log file    file = open("security.log", "r")    # Reading file contents    data = file.read()except FileNotFoundError:    print("Error: Security log file not found.")except PermissionError:    print("Error: Permission denied.")except OSError:    print("Error: Unable to access the file.")else:    print("File read successfully.")    print(data)finally:    if file is not None:        file.close()    print("File handling operation completed.")

```

Output (if file exists):

```plaintext
File read successfully.
[Security log contents]

File handling operation completed.

```

Output (if file does not exist):

```plaintext
Error: Security log file not found.
File handling operation completed.

```

### Explanation:

1. The `try` block attempts to open and read the security log file.
2. The `except` block handles errors such as missing files and permission issues.
3. The `else` block executes if the file is successfully read without an exception.
4. The `finally` block closes the file and executes regardless of whether an error occurs.

### Importance in Secure File Handling

- Prevents unexpected program termination.
- Handles file access errors safely.
- Ensures files are properly closed.
- Reduces the risk of resource leaks.
- Prevents detailed internal error messages from being displayed to unauthorized users.

Conclusion:

Exception handling makes file operations more reliable and secure. In production applications, using Python's `with open()` statement is generally preferable because it automatically closes files, even when an exception occurs.

## Q5. Demonstrate how Python logging can be used to record security events without exposing sensitive information.

### Answer:

Logging is the process of recording important events that occur during the execution of a program. Python provides a built-in `logging` module that allows developers to record application activities, warnings, errors, and security-related events.

In cybersecurity, logging is important for monitoring suspicious activities, investigating security incidents, and identifying unauthorized access attempts.

### Different Logging Levels

Python provides five commonly used logging levels:

<table>
  <tr><th>Level</th><th>Description</th><th>Example</th></tr>
  <tr><td>DEBUG</td><td>Detailed information for debugging</td><td>Checking application variables</td></tr>
  <tr><td>INFO</td><td>General application information</td><td>User logged in successfully</td></tr>
  <tr><td>WARNING</td><td>Indicates a potential problem</td><td>Multiple failed login attempts</td></tr>
  <tr><td>ERROR</td><td>An operation has failed</td><td>Unable to access a file</td></tr>
  <tr><td>CRITICAL</td><td>Serious security or application issue</td><td>Critical system failure</td></tr>
</table>

### Python Program: Recording Security Events

```plaintext
import logging# Configure logginglogging.basicConfig(    filename="security.log",    level=logging.INFO,    format="%(asctime)s - %(levelname)s - %(message)s")def login(username, password):    if username == "admin" and password == "admin123":        logging.info(            "Successful login attempt for user: %s",            username        )        print("Login Successful")    else:        logging.warning(            "Failed login attempt for user: %s",            username        )        print("Invalid Username or Password")# Testing loginlogin("admin", "admin123")login("guest", "wrong123")

```

Output:

```plaintext
Login Successful
Invalid Username or Password

```

Example security.log:

```plaintext
2026-11-02 10:30:15 - INFO - Successful login attempt for user: admin

2026-11-02 10:30:20 - WARNING - Failed login attempt for user: guest

```

### How Does Logging Protect Sensitive Information?

A security application should never record sensitive information such as:

- Plain-text passwords.
- Authentication tokens.
- API keys.
- Credit card details.
- Private encryption keys.

For example, the following approach is unsafe:

```plaintext
logging.info("User password: %s", password)

```

Instead, record only the necessary event:

```plaintext
logging.info("User authentication attempted")

```

### Security Benefits of Logging

1. Incident Detection: Helps identify suspicious activities.
2. Monitoring: Records login attempts and application events.
3. Investigation: Helps security professionals investigate incidents.
4. Accountability: Maintains a record of important activities.
5. Troubleshooting: Helps identify errors in security applications.

Conclusion:

Python logging helps maintain a record of security-related events. By avoiding sensitive information in log messages, applications can support security monitoring and incident investigation while reducing the risk of information leakage. Production systems should also protect log files against unauthorized access and modification.

## Q6. Describe how Pandas and Matplotlib can be applied to analyze and visualize data, explain with example.

### Answer:

Pandas and Matplotlib are popular Python libraries used for data analysis and visualization.

In cybersecurity, large amounts of data are generated through server logs, firewall records, network traffic, authentication systems, and intrusion detection systems.

Pandas and Matplotlib help security professionals analyze this data, identify suspicious patterns, and present the results visually.

### 1. Pandas

Pandas is a Python library used for data manipulation and analysis.

It provides two important data structures:

- Series: A one-dimensional labeled data structure.
- DataFrame: A two-dimensional table containing rows and columns.

Applications in Cybersecurity:

- Analyzing server logs.
- Identifying failed login attempts.
- Detecting suspicious IP addresses.
- Filtering network traffic records.
- Finding unusual login patterns.

### 2. Matplotlib

Matplotlib is a Python library used to create graphs and visual representations of data.

Applications in Cybersecurity:

- Visualizing failed login attempts.
- Displaying network traffic patterns.
- Comparing attack frequencies.
- Monitoring suspicious activities.
- Presenting security reports.

### Python Program: Analyzing Failed Login Attempts

First, install the required libraries:

```plaintext
pip install pandas matplotlib

```

Python Code:

```plaintext
import pandas as pdimport matplotlib.pyplot as plt# Sample security log datadata = {    "IP Address": [        "192.168.1.10",        "192.168.1.20",        "192.168.1.30",        "192.168.1.10",        "192.168.1.20",        "192.168.1.40"    ],    "Failed Attempts": [5, 12, 3, 8, 6, 15]}# Create DataFramedf = pd.DataFrame(data)# Display original dataprint("Security Log Data:")print(df)# Calculate total failed attempts per IPresult = df.groupby("IP Address")[    "Failed Attempts"].sum()print("\nTotal Failed Login Attempts:")print(result)# Visualize the dataresult.plot(kind="bar")plt.title("Failed Login Attempts by IP Address")

```

Output:

```plaintext
Security Log Data:

       IP Address  Failed Attempts
0    192.168.1.10                5
1    192.168.1.20               12
2    192.168.1.30                3
3    192.168.1.10                8
4    192.168.1.20                6
5    192.168.1.40               15

Total Failed Login Attempts:

192.168.1.10    13
192.168.1.20    18
192.168.1.30     3
192.168.1.40    15

```

Visualization:

The program generates a bar chart showing the total number of failed login attempts for each IP address.

[Network Log-Based SSH Brute-Force Attack Detection Model](https://images.openai.com/static-rsc-4/wWO72ejsCtgcMjcJhPDzcjsd-JlwV75t4foQIJ8fZskiypP25wzE96vFMMoG7XDFwpBm-1wyAGPS8QVPowiTqsSgg7Y7DwKEYlJ4duU8Vyeiz5OSM9ZWAX1v-bRgUhh-nOa8o2TXe6BaFYUsxDKQlaUgkDiZO6F7iVmrLAsK8Hk?purpose=inline)

[techscience.com](https://www.techscience.com/cmc/v68n1/41810/html?utm_source=chatgpt.com)

### Explanation:

1. Pandas is imported to process the security log data.
2. A dictionary stores IP addresses and their failed login attempts.
3. `pd.DataFrame()` converts the dictionary into a tabular structure.
4. `groupby()` groups records belonging to the same IP address.
5. `sum()` calculates the total failed login attempts for each IP.
6. Matplotlib generates a bar chart to visualize the results.

### Security Importance

The visualization helps security analysts identify IP addresses generating unusually high numbers of failed login attempts. Such activity may indicate password guessing or brute-force attempts.

However, high failed-login counts are indicators for investigation, not proof of an attack.

Conclusion:

Pandas helps organize, filter, and analyze security data, while Matplotlib presents the results through graphs and charts. Together, they are useful tools for security monitoring, log analysis, and threat detection.

## Q7. Explain how Faker can be used to generate synthetic data for testing security applications.

### Answer:

Faker is a Python library used to generate realistic but artificial data. This data is known as synthetic data.

Synthetic data resembles real-world information but does not need to contain actual personal information.

In cybersecurity, Faker is useful for testing applications without exposing real user information.

### Applications of Faker in Cybersecurity

1. Generating dummy usernames and email addresses.
2. Creating fake user registration records.
3. Testing login and authentication systems.
4. Generating sample security logs.
5. Testing database applications.
6. Simulating user information for security testing.

### Installation

Faker can be installed using the following command:

```plaintext
pip install Faker

```

### Python Program: Generating Synthetic User Data

```plaintext
from faker import Fakerimport pandas as pdimport random# Create Faker objectfake = Faker()# Store synthetic recordsrecords = []# Generate 10 fake user recordsfor i in range(10):    records.append({        "Username": fake.user_name(),        "Email": fake.email(),        "IP Address": fake.ipv4(),        "Login Attempts": random.randint(1, 15)    })# Convert records into DataFramedf = pd.DataFrame(records)# Display generated dataprint(df)

```

Sample Output:

```plaintext
       Username              Email          IP Address  Login Attempts
0      alex123       alex@gmail.com       192.168.1.10                5
1      john_45       john@gmail.com       10.0.0.25                   8
2      user789       user@gmail.com       172.16.0.15                 3
3      cyberman      cyber@gmail.com     192.168.2.20                12

```

Note: The output above is illustrative. Faker generates different values each time the program runs.

### Explanation:

1. `Faker()` creates an object that generates artificial data.
2. `fake.user_name()` generates a random username.
3. `fake.email()` generates an email address.
4. `fake.ipv4()` generates an IPv4 address.
5. `random.randint(1, 15)` generates a random number of login attempts.
6. The generated records are stored in a list.
7. Pandas converts the records into a DataFrame for easy analysis.

### Importance in Security Testing

- Data Privacy: Avoids using real users' personal information.
- Application Testing: Helps test registration and login functionality.
- Database Testing: Generates large amounts of sample records.
- Security Simulation: Helps simulate different user activities.
- Development: Allows developers to test applications without depending on production data.

Conclusion:

Faker is a useful library for generating synthetic data for cybersecurity applications. It helps developers test authentication systems, databases, and security monitoring tools while reducing the need to expose real user information. Generated data should still be handled carefully, especially when it is used in network or production environments.

## Q8. Illustrate how list comprehensions or generator expressions can be used to filter the data, explain with example.

### Answer:

Python provides list comprehensions and generator expressions to create and filter data efficiently.

They allow programmers to write shorter and more readable code compared to traditional loops.

In cybersecurity, these techniques can be used to filter suspicious IP addresses, identify failed login attempts, extract error messages from logs, and process network data.

### 1. List Comprehension

A list comprehension is a compact way of creating a new list from an existing iterable using an expression and an optional condition.

Syntax:

```plaintext
new_list = [expression for item in iterable if condition]

```

### 2. Generator Expression

A generator expression is similar to a list comprehension, but it generates values one at a time instead of storing all values in memory.

Syntax:

```plaintext
generator = (expression for item in iterable if condition)

```

### Python Program: Filtering Suspicious IP Addresses

```plaintext
# List of IP addressesip_addresses = [    "192.168.1.10",    "10.0.0.50",    "172.16.0.25",    "192.168.1.100",    "10.0.0.20"]# List of suspicious IP addressessuspicious_ips = [    "10.0.0.50",    "192.168.1.100"]# Using list comprehensiondetected_ips = [    ip for ip in ip_addresses    if ip in suspicious_ips]print("Suspicious IPs:", detected_ips)# Using generator expressiondetected_generator = (    ip for ip in ip_addresses    if ip in suspicious_ips)print("Generator Output:")for ip in detected_generator:    print(ip)

```

Output:

```plaintext
Suspicious IPs: ['10.0.0.50', '192.168.1.100']

Generator Output:
10.0.0.50
192.168.1.100

```

### Explanation:

1. `ip_addresses` contains all collected IP addresses.
2. `suspicious_ips` contains IP addresses identified as suspicious.
3. List comprehension checks each IP against the suspicious IP list.
4. Matching IP addresses are stored in `detected_ips`.
5. Generator expression performs the same filtering operation but produces results one at a time.
6. The `for` loop retrieves each generated IP address.

### Security Applications

- Filtering suspicious network traffic.
- Extracting failed login attempts.
- Identifying blocked IP addresses.
- Processing large security log files.
- Detecting unusual activities.

Conclusion:

List comprehensions and generator expressions make data filtering easier and more efficient. List comprehensions are suitable when the complete result is required, whereas generator expressions are useful when processing large datasets with limited memory.

## Q9. Explain how PEP 8 coding conventions can be applied to improve the readability of a Python security program.

### Answer:

PEP 8 stands for Python Enhancement Proposal 8. It is the official Python style guide that defines conventions for writing clean, readable, and consistent Python code.

Following PEP 8 makes programs easier to understand, maintain, debug, and collaborate on.

In cybersecurity, readable code is especially important because security programs often contain authentication logic, access controls, input validation, encryption operations, and log analysis.

### Important PEP 8 Guidelines

1. Use Meaningful Variable Names

Variable names should clearly describe their purpose.

Incorrect:

```plaintext
x = "192.168.1.100"

```

Correct:

```plaintext
suspicious_ip = "192.168.1.100"

```

2. Use Proper Indentation

Python recommends four spaces for each indentation level.

Incorrect:

```plaintext
if login_failed: print("Warning")

```

Correct:

```plaintext
if login_failed:    print("Warning")

```

3. Use Snake Case for Variables and Functions

Variable and function names should generally use lowercase letters with underscores.

Example:

```plaintext
def check_password_strength():    passfailed_login_count = 5

```

4. Use Uppercase for Constants

Constants should generally be written in uppercase letters.

Example:

```plaintext
MAX_LOGIN_ATTEMPTS = 5PASSWORD_MIN_LENGTH = 8

```

5. Use Proper Spacing

Use spaces around operators and after commas.

Incorrect:

```plaintext
attempts=5ip="192.168.1.100"

```

Correct:

```plaintext
attempts = 5ip = "192.168.1.100"

```

6. Write Meaningful Comments and Docstrings

Comments explain important parts of the program, while docstrings describe the purpose of functions, classes, or modules.

Example:

```plaintext
def detect_suspicious_ip(ip_address):    """    Checks whether an IP address exists    in the suspicious IP list.    """    suspicious_ips = ["192.168.1.100"]    return ip_address in suspicious_ips

```

### Complete Example: PEP 8-Compliant Security Program

```plaintext
# Maximum allowed failed login attemptsMAX_LOGIN_ATTEMPTS = 5def detect_brute_force(login_attempts):    """    Detects possible brute-force activity    based on failed login attempts.    """    if login_attempts >= MAX_LOGIN_ATTEMPTS:        return "Possible Brute Force Attack"    return "Normal Activity"# Test security functionfailed_attempts = 8result = detect_brute_force(failed_attempts)print("Security Status:", result)

```

Output:

```plaintext
Security Status: Possible Brute Force Attack

```

### Benefits of Following PEP 8

1. Improves code readability.
2. Makes debugging easier.
3. Maintains consistency across projects.
4. Simplifies collaboration between developers.
5. Makes security-related code easier to audit.
6. Reduces misunderstandings during maintenance.

Conclusion:

PEP 8 helps developers write clean, consistent, and maintainable Python programs. Following these conventions improves the readability of cybersecurity applications and makes security code easier to review and maintain. However, following PEP 8 alone does not guarantee that a program is secure.

## Q10. Describe the steps involved in implementing input validation using string operations, regular expressions, and boundary checks, with suitable examples.

### Answer:

Input validation is the process of checking whether the data provided by a user meets the expected requirements before processing or storing it.

It is an important security practice because applications frequently receive input from users, websites, APIs, and external systems.

Improper input validation can lead to security vulnerabilities such as SQL injection, cross-site scripting, invalid data processing, and application errors.

### Steps Involved in Input Validation

Step 1: Identify Expected Input

First, determine what type of input the application expects.

For example:

- Username: Text.
- Age: Integer.
- Email: Valid email format.
- Password: Minimum length requirement.

Step 2: Apply String Operations

String operations can be used to remove unnecessary spaces, check empty values, and verify the input format.

Common string methods:

<table>
  <tr><th>Method</th><th>Purpose</th></tr>
  <tr><td>strip()</td><td>Removes leading and trailing spaces</td></tr>
  <tr><td>lower()</td><td>Converts text to lowercase</td></tr>
  <tr><td>isalpha()</td><td>Checks whether all characters are letters</td></tr>
  <tr><td>isdigit()</td><td>Checks whether all characters are digits</td></tr>
  <tr><td>isalnum()</td><td>Checks whether all characters are letters or numbers</td></tr>
</table>

Example:

```plaintext
username = "  Jayesh123  "username = username.strip()if username:    print("Valid non-empty input:", username)else:    print("Username cannot be empty")

```

Output:

```plaintext
Valid non-empty input: Jayesh123

```

Step 3: Apply Regular Expressions

Regular expressions validate whether the input follows a predefined pattern.

Example:

```plaintext
import reemail = "jayesh@gmail.com"pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'if re.fullmatch(pattern, email):    print("Valid Email")else:    print("Invalid Email")

```

Output:

```plaintext
Valid Email

```

Step 4: Apply Boundary Checks

Boundary checks ensure that the input falls within an acceptable range.

For example:

- Age must be between 18 and 60.
- Password must contain at least 8 characters.
- Login attempts must not exceed a defined limit.
- File size must not exceed the allowed maximum.

Example:

```plaintext
age = 24if 18 <= age <= 60:    print("Age is within the allowed range")else:    print("Invalid Age")

```

Output:

```plaintext
Age is within the allowed range

```

### Complete Python Program: User Input Validation

```plaintext
import redef validate_user(username, email, age):    # String validation    username = username.strip()    if not username:        return "Username cannot be empty"    # Username pattern validation    if not re.fullmatch(r'[A-Za-z0-9_]{5,15}', username):        return "Invalid Username"    # Email validation    email_pattern = (        r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'    )    if not re.fullmatch(email_pattern, email):        return "Invalid Email"    # Boundary validation    if not 18 <= age <= 60:        return "Invalid Age"    return "All Inputs are Valid"# User detailsusername = "Jayesh_123"email = "jayesh@gmail.com"age = 24print(validate_user(username, email, age))

```

Output:

```plaintext
All Inputs are Valid

```

### Security Importance of Input Validation

- Prevents invalid data from entering applications.
- Helps reduce unexpected application errors.
- Enforces application-specific input requirements.
- Reduces the risk of certain injection attacks when combined with other controls.
- Improves the reliability of user registration and authentication systems.

Conclusion:

Input validation is an essential part of secure application development. String operations, regular expressions, and boundary checks work together to validate user input. For complete protection, input validation must be combined with parameterized database queries, context-aware output encoding, and other security controls.

## Q11. Differentiate between multithreading and multiprocessing in Python.

### Answer:

Multithreading and multiprocessing are two techniques used in Python to execute multiple tasks efficiently.

Both techniques help improve program performance, but they work differently in terms of memory management, CPU utilization, and execution.

### 1. Multithreading

Multithreading is a technique in which multiple threads execute within a single process.

Threads share the same memory space and resources of their parent process.

It is particularly useful for I/O-bound tasks, where programs spend time waiting for operations such as file access, network communication, or database queries.

Cybersecurity Applications:

- Monitoring multiple network connections.
- Reading multiple security log files.
- Performing network scanning.
- Handling multiple user requests.
- Monitoring multiple system events.

### 2. Multiprocessing

Multiprocessing is a technique in which multiple independent processes execute simultaneously.

Each process has its own memory space and Python interpreter. It can utilize multiple CPU cores to perform computationally intensive tasks.

Cybersecurity Applications:

- Password hash analysis.
- Large-scale log processing.
- Malware analysis tasks.
- Encryption and decryption computations.
- Processing large security datasets.

### Python Program: Multithreading

```plaintext
import threadingimport timedef scan_port(port):    print("Scanning Port:", port)    time.sleep(1)    print("Port Scan Completed:", port)ports = [21, 22, 80, 443]threads = []for port in ports:    thread = threading.Thread(        target=scan_port,        args=(port,)    )    threads.append(thread)    thread.start()for thread in threads:    thread.join()print("All Port Scans Completed")

```

Sample Output:

```plaintext
Scanning Port: 21
Scanning Port: 22
Scanning Port: 80
Scanning Port: 443

Port Scan Completed: 21
Port Scan Completed: 22
Port Scan Completed: 80
Port Scan Completed: 443

All Port Scans Completed

```

Here, multiple threads perform port-related tasks concurrently instead of waiting for each task to finish before starting the next one.

### Python Program: Multiprocessing

```plaintext
import multiprocessingimport osdef analyze_data(number):    result = number * number    print(        "Process ID:",        os.getpid(),        "Result:",        result    )if __name__ == "__main__":    numbers = [2, 4, 6, 8]    processes = []    for number in numbers:        process = multiprocessing.Process(            target=analyze_data,            args=(number,)        )        processes.append(process)        process.start()    for process in processes:        process.join()    print("All Analysis Completed")

```

Sample Output:

```plaintext
Process ID: 1201 Result: 4
Process ID: 1202 Result: 16
Process ID: 1203 Result: 36
Process ID: 1204 Result: 64

All Analysis Completed

```

Note: Process IDs and output order will vary each time the program runs.

### Difference Between Multithreading and Multiprocessing

<table>
  <tr><th>Feature</th><th>Multithreading</th><th>Multiprocessing</th></tr>
  <tr><td>Basic concept</td><td>Multiple threads in one process</td><td>Multiple independent processes</td></tr>
  <tr><td>Memory</td><td>Shared memory</td><td>Separate memory</td></tr>
  <tr><td>CPU utilization</td><td>Limited for CPU-bound Python code by the GIL</td><td>Can utilize multiple CPU cores</td></tr>
  <tr><td>Resource usage</td><td>Generally lower</td><td>Generally higher</td></tr>
  <tr><td>Communication</td><td>Easier through shared memory</td><td>Requires inter-process communication</td></tr>
  <tr><td>Execution</td><td>Concurrent; true parallelism depends on workload and Python implementation</td><td>Can execute in parallel on multiple cores</td></tr>
  <tr><td>Best suited for</td><td>I/O-bound tasks</td><td>CPU-bound tasks</td></tr>
  <tr><td>Example</td><td>Network monitoring</td><td>Large-scale data processing</td></tr>
</table>

### What is GIL?

GIL stands for Global Interpreter Lock. In traditional CPython builds, it is a mechanism that allows only one thread at a time to execute Python bytecode within a process.

Because of the GIL, multithreading generally does not provide true parallel execution for CPU-bound Python code in standard CPython builds.

Multiprocessing avoids this limitation by using separate processes.

Conclusion:

Multithreading is useful for handling multiple I/O-bound operations, while multiprocessing is suitable for CPU-intensive operations. Both techniques are important in cybersecurity applications, depending on the type of task and performance requirements.

## Q12. Compare list comprehensions and generator expressions in terms of memory usage and execution behavior.

### Answer:

List comprehensions and generator expressions are Python features used to create and process data efficiently.

Both allow developers to generate values from an iterable, but they differ in memory consumption, execution behavior, and performance.

### 1. List Comprehension

A list comprehension creates a complete list in memory immediately.

Syntax:

```plaintext
new_list = [expression for item in iterable]

```

Example:

```plaintext
numbers = [1, 2, 3, 4, 5]squares = [num ** 2 for num in numbers]print(squares)

```

Output:

```plaintext
[1, 4, 9, 16, 25]

```

Here, all the square values are calculated and stored in a list.

### 2. Generator Expression

A generator expression produces values one at a time when required.

Syntax:

```plaintext
generator = (expression for item in iterable)

```

Example:

```plaintext
numbers = [1, 2, 3, 4, 5]squares = (num ** 2 for num in numbers)for value in squares:    print(value)

```

Output:

```plaintext
1
4
9
16
25

```

Here, values are generated one at a time instead of storing the entire result in memory.

### Comparison

<table>
  <tr><th>Feature</th><th>List Comprehension</th><th>Generator Expression</th></tr>
  <tr><td>Brackets</td><td>Square brackets []</td><td>Parentheses ()</td></tr>
  <tr><td>Memory usage</td><td>Higher for large results</td><td>Generally lower</td></tr>
  <tr><td>Execution</td><td>Eager execution</td><td>Lazy execution</td></tr>
  <tr><td>Storage</td><td>Stores all generated values</td><td>Generates values when requested</td></tr>
  <tr><td>Access</td><td>Supports indexing</td><td>Does not support direct indexing</td></tr>
  <tr><td>Reusability</td><td>Can be iterated multiple times</td><td>Usually consumed once</td></tr>
  <tr><td>Performance</td><td>Often faster for small collections</td><td>Useful for large or streamed data</td></tr>
  <tr><td>Best suited for</td><td>Small and medium datasets</td><td>Large datasets</td></tr>
</table>

### Example: Processing Security Logs

Suppose a security application needs to identify all failed login attempts from a large collection of log records.

Using List Comprehension:

```plaintext
logs = [    "Login Successful",    "Login Failed",    "Login Successful",    "Login Failed",    "Login Failed"]failed_logs = [    log for log in logs    if log == "Login Failed"]print(failed_logs)

```

Output:

```plaintext
[
    'Login Failed',
    'Login Failed',
    'Login Failed'
]

```

Using Generator Expression:

```plaintext
logs = [    "Login Successful",    "Login Failed",    "Login Successful",    "Login Failed",    "Login Failed"]failed_logs = (    log for log in logs    if log == "Login Failed")for log in failed_logs:    print(log)

```

Output:

```plaintext
Login Failed
Login Failed
Login Failed

```

### Memory Usage Example

```plaintext
import sys# List comprehensionlist_data = [x for x in range(10000)]# Generator expressiongenerator_data = (x for x in range(10000))print("List Memory:", sys.getsizeof(list_data), "bytes")print("Generator Memory:", sys.getsizeof(generator_data), "bytes")

```

Output:

The generator object generally occupies significantly less memory than the complete list.

Exact memory values depend on the Python version and system.

### Security Applications

- List comprehensions can be used to create filtered security reports.
- Generator expressions can process large log files without loading all filtered results into memory.
- Both techniques can help extract suspicious activities.
- Generators are especially useful when handling large security datasets.

Conclusion:

List comprehensions create and store all results in memory, whereas generator expressions produce values one at a time. List comprehensions are suitable when the complete result is needed, while generator expressions are more memory-efficient when processing large datasets or continuous streams of data.

## Q13. Analyze how outdated third-party packages can affect the security of a Python application.

### Answer:

Third-party packages are external libraries developed by individuals or organizations that provide additional functionality to Python applications.

Python developers commonly use third-party packages such as:

- Requests – For HTTP requests.
- Django – For web application development.
- Flask – For web development.
- NumPy – For numerical operations.
- Pandas – For data analysis.
- Cryptography – For cryptographic operations.

These packages save development time, but using outdated or vulnerable versions can introduce serious security risks.

### How Outdated Packages Affect Security

1. Known Security Vulnerabilities

Older package versions may contain publicly known security vulnerabilities.

Attackers can exploit these vulnerabilities to gain unauthorized access, execute malicious code, or access sensitive information.

For example, an outdated web framework may contain a vulnerability that allows remote code execution.

2. Remote Code Execution (RCE)

Some vulnerable packages may allow attackers to execute unauthorized commands on the server.

This can result in:

- Unauthorized system access.
- Data theft.
- Installation of malicious software.
- Complete application compromise.

3. Data Leakage

Outdated packages may contain vulnerabilities that expose sensitive information such as:

- User credentials.
- Session information.
- Personal data.
- Database records.
- Authentication tokens.

4. SQL Injection Vulnerabilities

An outdated database-related package may contain vulnerabilities or insecure query-handling behavior that can increase the risk of SQL injection.

5. Dependency Vulnerabilities

Python applications often depend on multiple third-party packages.

A package may depend on other libraries, which may also contain vulnerabilities.

This creates a dependency chain in which a vulnerability in one component can affect the entire application.

6. Lack of Security Updates

Outdated packages may no longer receive security patches and bug fixes.

As a result, known vulnerabilities can remain present in the application.

### Example: Checking Installed Python Packages

Python provides the `pip` package manager to install and manage third-party packages.

Command to list installed packages:

```plaintext
pip list

```

Command to check outdated packages:

```plaintext
pip list --outdated

```

Command to check package dependencies for known vulnerabilities:

```plaintext
pip-audit

```

Install the auditing tool using:

```plaintext
pip install pip-audit

```

Example output:

```plaintext
Found 2 known vulnerabilities in 1 package

Package       Version
--------------------------------
example-lib   1.0.0

Vulnerability: Known security issue
Fix Version: 1.2.0

```

Illustrative output only; actual results depend on installed packages and vulnerability databases.

### Best Practices to Protect Python Applications

<table>
  <tr><th>Best Practice</th><th>Description</th></tr>
  <tr><td>Regular Updates</td><td>Keep packages updated with security patches.</td></tr>
  <tr><td>Vulnerability Scanning</td><td>Use tools such as pip-audit to identify vulnerable dependencies.</td></tr>
  <tr><td>Version Pinning</td><td>Specify tested dependency versions.</td></tr>
  <tr><td>Virtual Environments</td><td>Isolate project dependencies using venv.</td></tr>
  <tr><td>Dependency Review</td><td>Install packages only from trusted sources.</td></tr>
  <tr><td>Remove Unused Packages</td><td>Reduce the application&#39;s attack surface.</td></tr>
  <tr><td>Monitor Advisories</td><td>Follow security advisories for important dependencies.</td></tr>
</table>

### Example: Updating a Python Package

```plaintext
# Check outdated packages
pip list --outdated

# Update a specific package
pip install --upgrade requests

# Verify installed version
pip show requests

```

### Security Importance

Keeping third-party packages updated helps:

1. Reduce the risk of known vulnerabilities.
2. Prevent attackers from exploiting outdated software.
3. Improve application reliability.
4. Protect sensitive user information.
5. Maintain a secure software development environment.

Conclusion:

Outdated third-party packages can introduce security vulnerabilities into Python applications. Regular updates, dependency auditing, version management, and the use of trusted libraries help reduce these risks. Developers should regularly review dependencies to maintain application security.

## Q14. Differentiate between local and global variables and analyze the risks of using global state in a multi-user application.

### Answer:

Variables are used in Python to store data that can be accessed and modified during program execution.

Based on their scope, variables are mainly classified into local variables and global variables.

### 1. Local Variables

A local variable is declared inside a function and can generally be accessed only within that function.

It exists during the execution of the function.

Example:

```plaintext
def login_user():    username = "Jayesh"    print("Username:", username)login_user()

```

Output:

```plaintext
Username: Jayesh

```

Explanation:

- `username` is a local variable.
- It is declared inside the `login_user()` function.
- It can be accessed within that function.
- It cannot normally be accessed directly outside the function.

### 2. Global Variables

A global variable is declared outside all functions and can be accessed throughout the module.

To modify a module-level global variable inside a function, Python uses the `global` keyword.

Example:

```plaintext
login_attempts = 0def failed_login():    global login_attempts    login_attempts += 1    print("Failed Attempts:", login_attempts)failed_login()failed_login()

```

Output:

```plaintext
Failed Attempts: 1
Failed Attempts: 2

```

Explanation:

- `login_attempts` is a global variable.
- It is declared outside the function.
- The `global` keyword allows the function to modify it.
- Its updated value remains available throughout the module.

### Difference Between Local and Global Variables

<table>
  <tr><th>Feature</th><th>Local Variable</th><th>Global Variable</th></tr>
  <tr><td>Declaration</td><td>Inside a function</td><td>Outside functions</td></tr>
  <tr><td>Scope</td><td>Limited to its function</td><td>Accessible throughout its module</td></tr>
  <tr><td>Lifetime</td><td>Usually during function execution</td><td>Generally while the module remains active</td></tr>
  <tr><td>Access</td><td>Within the function</td><td>From functions and other module code</td></tr>
  <tr><td>Modification</td><td>Directly within its scope</td><td>Requires global to rebind inside a function</td></tr>
  <tr><td>Security</td><td>Helps isolate temporary data</td><td>Can introduce shared-state risks</td></tr>
</table>

### Risks of Using Global State in a Multi-User Application

A multi-user application allows several users to access the application simultaneously.

Using global variables to store user-specific information can create security and reliability problems.

1. Data Leakage Between Users

If a global variable stores information belonging to one user, another user's request may access or overwrite the same information.

Example:

```plaintext
current_user = Nonedef login(username):    global current_user    current_user = username    print("Logged in:", current_user)login("Jayesh")login("Rahul")

```

Output:

```plaintext
Logged in: Jayesh
Logged in: Rahul

```

Here, the second login overwrites the first user's information.

If a multi-user web application uses this design to maintain current user identity, one user's data may accidentally be associated with another user's request.

2. Race Conditions

When multiple threads access and modify the same global variable, their operations may interfere with one another.

This can cause incorrect results and inconsistent application states.

3. Unauthorized Data Access

Poorly managed global variables may expose sensitive user information to other requests or application components.

4. Difficulty in Debugging

Global variables can be modified from different parts of a program, making it difficult to identify where unexpected changes occur.

5. Poor Scalability

Global state makes applications harder to maintain and scale across multiple processes or servers.

### Recommended Security Practices

- Use local variables for temporary operations.
- Maintain user sessions separately.
- Avoid storing passwords and authentication tokens in shared global variables.
- Use thread-safe mechanisms when shared state is necessary.
- Use databases or appropriate session-management systems for user-specific information.
- Apply proper access control to prevent unauthorized data access.

Conclusion:

Local variables are limited to their functions, whereas global variables can be accessed across their module. Global variables can create data leakage, race conditions, and security problems in multi-user applications. Therefore, user-specific information should be managed through secure session handling and properly isolated data structures instead of shared global state.

## Q15. Analyze how SQL injection can occur when user input is directly concatenated into a database query. Compare string concatenation with parameterized queries and explain the security benefits of the latter.

### Answer:

SQL Injection (SQLi) is a database security vulnerability that occurs when an application inserts untrusted user input directly into an SQL query without proper separation between data and SQL commands.

Attackers can exploit this vulnerability to manipulate database queries and perform unauthorized database operations.

SQL injection is one of the major security risks in web applications that interact with databases.

### 1. How SQL Injection Occurs

Consider a login application that accepts a username and password.

The application checks the credentials using an SQL query.

Suppose the original query is:

```plaintext
SELECT * FROM users
WHERE username = 'admin'
AND password = '12345';

```

If the application directly concatenates user input into the SQL query, an attacker may enter specially crafted input to change the query's intended logic.

For example, the username input could be:

```plaintext
' OR '1'='1' --

```

This may transform the query into:

```plaintext
SELECT * FROM users
WHERE username = '' OR '1'='1' --'
AND password = 'anything';

```

### Why Does This Work?

- `'` closes the original string value.
- `OR` introduces an alternative condition.
- `'1'='1'` is always true.
- `--` starts an SQL comment in many SQL dialects, potentially ignoring the remaining query text.

As a result, the original authentication condition may be bypassed, depending on the database and query construction.

SQL Injection Attack Flow

Attacker enters malicious input

Specially crafted username or password

Application concatenates input into SQL

User input becomes part of the SQL command

Database executes manipulated query

The original query logic is changed

Possible unauthorized access

Authentication bypass or unauthorized data access

### 2. SQL Injection Using String Concatenation

String concatenation combines different strings to create a complete SQL query.

Vulnerable Python Program:

```plaintext
import sqlite3# Connect to databaseconnection = sqlite3.connect("users.db")cursor = connection.cursor()username = input("Enter Username: ")password = input("Enter Password: ")# Vulnerable queryquery = (    "SELECT * FROM users WHERE username = '"    + username    + "' AND password = '"    + password    + "'")cursor.execute(query)result = cursor.fetchone()if result:    print("Login Successful")else:    print("Invalid Credentials")connection.close()

```

### Problems with String Concatenation

1. User input becomes part of the SQL command.
2. Attackers may manipulate query conditions.
3. Authentication mechanisms may be bypassed.
4. Sensitive database information may be exposed.
5. Unauthorized database operations may become possible.

### 3. SQL Injection Prevention Using Parameterized Queries

Parameterized queries separate SQL commands from user-supplied values.

Instead of directly inserting user input into the query, placeholders are used.

The database driver treats the supplied values as data rather than executable SQL syntax.

Secure Python Program:

```plaintext
import sqlite3# Connect to databaseconnection = sqlite3.connect("users.db")cursor = connection.cursor()username = input("Enter Username: ")password = input("Enter Password: ")# Secure parameterized queryquery = """SELECT * FROM usersWHERE username = ? AND password = ?"""cursor.execute(query, (username, password))result = cursor.fetchone()if result:    print("Login Successful")else:    print("Invalid Credentials")connection.close()

```

### Explanation:

1. The SQL query uses `?` placeholders.
2. User input is supplied separately through a tuple.
3. SQLite handles the values as data.
4. SQL syntax entered by the user cannot change the intended query structure.
5. This significantly reduces the risk of SQL injection.

Important: This example demonstrates parameterized queries. A real authentication system must store securely hashed passwords and verify them using an appropriate password-hashing algorithm rather than querying a plain-text password column.

### 4. Difference Between String Concatenation and Parameterized Queries

<table>
  <tr><th>Feature</th><th>String Concatenation</th><th>Parameterized Queries</th></tr>
  <tr><td>Query construction</td><td>Combines SQL and user input</td><td>Separates SQL and user input</td></tr>
  <tr><td>Security</td><td>Vulnerable to SQL injection</td><td>Protects against SQL injection through values</td></tr>
  <tr><td>Input handling</td><td>Input becomes part of SQL syntax</td><td>Input is treated as data</td></tr>
  <tr><td>Query structure</td><td>Can be manipulated</td><td>Remains fixed</td></tr>
  <tr><td>Maintenance</td><td>Difficult to manage safely</td><td>Easier to maintain</td></tr>
  <tr><td>Recommendation</td><td>Not recommended</td><td>Recommended</td></tr>
</table>

### 5. Security Benefits of Parameterized Queries

1. Prevents SQL Injection

User input cannot change the intended SQL query structure when supplied as parameter values.

2. Protects Database Information

Reduces the possibility of unauthorized access caused by SQL injection.

3. Maintains Query Structure

SQL commands and user data are handled separately.

4. Improves Code Readability

Parameterized queries make database operations easier to understand and maintain.

5. Reduces Input-Handling Errors

The database driver handles parameter values appropriately rather than requiring developers to manually construct SQL strings.

### 6. Additional SQL Injection Prevention Techniques

- Use parameterized queries for all user-supplied values.
- Apply proper authentication and authorization.
- Follow the principle of least privilege for database accounts.
- Avoid exposing detailed database error messages.
- Keep database libraries and frameworks updated.
- Use input validation as an additional security layer.
- Conduct regular security testing.

Conclusion:

SQL injection occurs when untrusted user input is directly concatenated into SQL queries. Attackers can exploit this weakness to manipulate database commands and potentially access unauthorized information. Parameterized queries provide a much safer approach by separating SQL statements from user input. Therefore, developers should always prefer parameterized queries when interacting with databases.

# Important Python Concepts – Quick Revision

The following table summarizes the major concepts covered in the assignment.

<table>
  <tr><th>No.</th><th>Topic</th><th>Important Python concepts</th></tr>
  <tr><td>1</td><td>Functions</td><td>def, arguments, return</td></tr>
  <tr><td>2</td><td>Data Structures</td><td>Lists, Sets, Dictionaries</td></tr>
  <tr><td>3</td><td>Regular Expressions</td><td>re, fullmatch()</td></tr>
  <tr><td>4</td><td>Exception Handling</td><td>try, except, else, finally</td></tr>
  <tr><td>5</td><td>Logging</td><td>logging.info(), logging.warning()</td></tr>
  <tr><td>6</td><td>Data Analysis</td><td>Pandas, Matplotlib</td></tr>
  <tr><td>7</td><td>Synthetic Data</td><td>Faker</td></tr>
  <tr><td>8</td><td>Data Filtering</td><td>List comprehension, generators</td></tr>
  <tr><td>9</td><td>Coding Standards</td><td>PEP 8</td></tr>
  <tr><td>10</td><td>Input Validation</td><td>String methods, Regex, boundary checks</td></tr>
  <tr><td>11</td><td>Parallel Execution</td><td>Multithreading, Multiprocessing</td></tr>
  <tr><td>12</td><td>Memory Management</td><td>List vs Generator</td></tr>
  <tr><td>13</td><td>Package Security</td><td>Dependencies, pip-audit</td></tr>
  <tr><td>14</td><td>Variable Scope</td><td>Local and Global variables</td></tr>
  <tr><td>15</td><td>Database Security</td><td>SQL Injection, Parameterized Queries</td></tr>
</table>

## Important Instructions for Your Assignment Submission

According to the assignment document:

- Subject: Python Programming for Security
- Assignment: CCA – II
- Programme: F.Y. [M.Sc](http://M.Sc). Cyber Security, Semester I
- Submission date: 3 November 2026
- Submission format: PDF
- File naming format: `rollno_name.pdf`

### My recommendations for writing the assignment

1. Write each question before its corresponding answer.
2. Underline important headings and keywords.
3. Maintain proper indentation when writing Python programs.
4. Include the output below each program.
5. Draw the SQL injection flow diagram for Question 15.
6. Use tables wherever comparisons are required.
7. Keep the conclusion for each answer.

Important: Before submitting, test the Python programs on your system. Some sample outputs in this assignment are illustrative, and actual results may vary depending on the input, Python version, and installed libraries.

This covers all 15 questions from your CCA II assignment in a detailed, structured, and cybersecurity-focused format.
