# **Case Study 1: Banking and Financial Security Database**

Short and exam-ready answers | MySQL 8.0

# **Q1. SQL Statements**

### **(a) Create customer and account tables**

```plaintext
CREATE DATABASE bankdb;
USE bankdb;

CREATE TABLE customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE
);

CREATE TABLE account (
    acc_no INT PRIMARY KEY,
    customer_id INT,
    balance DECIMAL(12,2) CHECK (balance >= 0),
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
);

```

**Explanation:** PRIMARY KEY uniquely identifies records, NOT NULL prevents empty names, UNIQUE prevents duplicate emails, FOREIGN KEY maintains relationships and CHECK prevents negative balances.

### **(b) Insert five records and display balances above ₹50,000**

```plaintext
INSERT INTO account VALUES
(101, 1, 75000),
(102, 2, 45000),
(103, 3, 120000),
(104, 4, 60000),
(105, 5, 30000);

SELECT * FROM account
WHERE balance > 50000
ORDER BY balance DESC;

```

**Output:**

<table>
  <tr><th>Account No.</th><th>Balance</th></tr>
  <tr><td>103</td><td>120000</td></tr>
  <tr><td>101</td><td>75000</td></tr>
  <tr><td>104</td><td>60000</td></tr>
</table>

### **(c) Create account_public view**

```plaintext
CREATE VIEW account_public AS
SELECT acc_no, balance
FROM account;

SELECT * FROM account_public;

```

**Explanation:** A view displays selected columns and hides unnecessary information.

### **(d) Transfer ₹5,000 between accounts**

```plaintext
START TRANSACTION;

UPDATE account
SET balance = balance - 5000
WHERE acc_no = 101 AND balance >= 5000;

UPDATE account
SET balance = balance + 5000
WHERE acc_no = 102;

COMMIT;

```

**ROLLBACK command:**

```plaintext
ROLLBACK;

```

**Explanation:** COMMIT saves changes permanently. ROLLBACK cancels changes if any operation fails. In practice, verify both UPDATE operations before COMMIT.

# **Q2. Risk Register Management**

### **(a) Create risk_register table and insert records**

```plaintext
CREATE TABLE risk_register (
    risk_id INT PRIMARY KEY,
    asset VARCHAR(100),
    threat VARCHAR(100),
    likelihood INT CHECK (likelihood BETWEEN 1 AND 5),
    impact INT CHECK (impact BETWEEN 1 AND 5),
    status VARCHAR(30)
);

```

**Insert five records:**

```plaintext
INSERT INTO risk_register VALUES
(1, 'Customer Database', 'Phishing', 4, 5, 'OPEN'),
(2, 'Banking Portal', 'Credential Theft', 5, 5, 'OPEN'),
(3, 'Payment Gateway', 'Fund Transfer', 3, 5, 'MITIGATED'),
(4, 'Employee PC', 'Malware', 3, 3, 'MITIGATED'),
(5, 'Bank Server', 'DDoS Attack', 2, 4, 'OPEN');

```

### **(b) Calculate risk score using CASE**

```plaintext
SELECT risk_id, asset,
       likelihood * impact AS risk_score,
       CASE
           WHEN likelihood * impact >= 15 THEN 'High'
           WHEN likelihood * impact BETWEEN 8 AND 14 THEN 'Medium'
           ELSE 'Low'
       END AS risk_level
FROM risk_register;

```

**Explanation:** Risk score = Likelihood × Impact. CASE classifies risks into High, Medium and Low.

### **(c) Reduce likelihood by 2 for MITIGATED risks**

```plaintext
UPDATE risk_register
SET likelihood = GREATEST(likelihood - 2, 1)
WHERE status = 'MITIGATED';

```

**Explanation:** GREATEST() ensures likelihood never becomes less than 1.

# **Q3. Database Security and Triggers**

### **(a) Create bank_clerk user and grant privileges**

```plaintext
CREATE USER 'bank_clerk'@'localhost'
IDENTIFIED BY 'Clerk@12345';

GRANT SELECT, INSERT
ON bankdb.customer
TO 'bank_clerk'@'localhost';

```

**Explanation:** The clerk can view and insert customer records but cannot update or delete them.

### **(b) Create bank_auditor role**

```plaintext
CREATE ROLE 'bank_auditor';

GRANT SELECT ON bankdb.account
TO 'bank_auditor';

CREATE USER 'auditor1'@'localhost'
IDENTIFIED BY 'Audit@12345';

GRANT 'bank_auditor'
TO 'auditor1'@'localhost';

SET DEFAULT ROLE 'bank_auditor'
TO 'auditor1'@'localhost';

```

**Explanation:** The auditor receives read-only access to account information.

### **(c) Create employee_public view excluding salary**

```plaintext
CREATE TABLE employee (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2)
);

CREATE VIEW employee_public AS
SELECT emp_id, emp_name, department
FROM employee;

CREATE USER 'support_user'@'localhost'
IDENTIFIED BY 'Support@12345';

GRANT SELECT ON bankdb.employee_public
TO 'support_user'@'localhost';

```

**Explanation:** The view hides salary information and allows authorised support users to access only permitted employee details.

### **(d) Create trigger to record account balance changes**

**Step 1: Create audit table**

```plaintext
CREATE TABLE account_audit (
    audit_id INT AUTO_INCREMENT PRIMARY KEY,
    acc_no INT,
    old_balance DECIMAL(12,2),
    new_balance DECIMAL(12,2),
    change_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

**Step 2: Create trigger**

```plaintext
DELIMITER //

CREATE TRIGGER account_balance_audit
AFTER UPDATE ON account
FOR EACH ROW
BEGIN
    IF OLD.balance <> NEW.balance THEN
        INSERT INTO account_audit
        (acc_no, old_balance, new_balance, change_time)
        VALUES
        (OLD.acc_no, OLD.balance, NEW.balance, NOW());
    END IF;
END //

DELIMITER ;

```

**Explanation:** The trigger automatically records old balance, new balance, account number and change time whenever an account balance changes.

# **Q4. Auditing, Backup and Recovery**

### **(a) Create audit_log table and insert sample records**

```plaintext
CREATE TABLE audit_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    event_type VARCHAR(50),
    event_description VARCHAR(255),
    event_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

**Insert records:**

```plaintext
INSERT INTO audit_log
(username, event_type, event_description)
VALUES
('rahul', 'LOGIN', 'User logged in'),
('rahul', 'UPDATE', 'Account balance updated'),
('admin', 'DELETE', 'Customer record deleted');

SELECT * FROM audit_log;

```

**Explanation:** Audit logs maintain records of login, update and delete activities for security monitoring.

### **(b) Backup and restore bankdb using mysqldump and mysql**

**Take full backup (Terminal):**

```plaintext
mysqldump -u root -p bankdb > bankdb_backup.sql

```

**Create database before restoring:**

```plaintext
mysql -u root -p -e "CREATE DATABASE bankdb;"

```

**Restore backup:**

```plaintext
mysql -u root -p bankdb < bankdb_backup.sql

```

**Verify restoration:**

```plaintext
USE bankdb;
SHOW TABLES;

```

**Explanation:**

- `mysqldump` creates a database backup.
- `mysql` restores the backup.
- Backups protect data against accidental loss and system failures.

### **(c) Identify users with more than three failed logins in the last hour**

```plaintext
SELECT username, COUNT(*) AS failed_attempts
FROM login_audit
WHERE login_status = 'FAILED'
AND login_time >= NOW() - INTERVAL 1 HOUR
GROUP BY username
HAVING COUNT(*) > 3;

```

**Explanation:**

- WHERE filters failed login attempts.
- COUNT() counts failed attempts.
- GROUP BY groups records by username.
- HAVING displays users with more than three failures.

**Security purpose:** Helps detect brute-force attacks and suspicious login activities.

## **Quick Revision – Important SQL Commands**

<table>
  <tr><th>SQL Command</th><th>Purpose</th></tr>
  <tr><td>CREATE TABLE</td><td>Creates a table</td></tr>
  <tr><td>INSERT</td><td>Adds records</td></tr>
  <tr><td>SELECT</td><td>Retrieves records</td></tr>
  <tr><td>UPDATE</td><td>Modifies records</td></tr>
  <tr><td>CREATE VIEW</td><td>Creates a virtual table</td></tr>
  <tr><td>START TRANSACTION</td><td>Begins a transaction</td></tr>
  <tr><td>COMMIT</td><td>Saves changes</td></tr>
  <tr><td>ROLLBACK</td><td>Cancels changes</td></tr>
  <tr><td>GRANT</td><td>Provides permissions</td></tr>
  <tr><td>CREATE ROLE</td><td>Creates a user role</td></tr>
  <tr><td>CREATE TRIGGER</td><td>Automates database actions</td></tr>
  <tr><td>mysqldump</td><td>Takes database backup</td></tr>
</table>

**Exam tip:** Remember the SQL syntax and the one-line explanation for each query. These are the main concepts tested in this case study.
