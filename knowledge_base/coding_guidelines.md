

\# Python and General Software Engineering Coding Guidelines



\## 1. Input Validation

Always validate external user input before processing it. Check for missing values, unexpected data types, invalid formats, and values outside the accepted range. Never assume that input is valid simply because it was received by the application.



\## 2. Division by Zero

Before performing division, verify that the denominator is not zero. Handle zero values explicitly to prevent runtime exceptions. Consider how the function should behave when the denominator is missing or invalid.



\## 3. Null Value Handling

Check whether variables or function parameters may contain None or null values before performing operations on them. Use appropriate validation and fallback behavior to prevent unexpected runtime errors.



\## 4. Exception Handling

Use appropriate exception handling around operations that may fail, such as file access, network requests, database operations, and type conversions. Handle expected exceptions specifically and avoid silently swallowing errors.



\## 5. Credential Security

Never hardcode passwords, API keys, authentication tokens, or other secrets in source code. Use environment variables or a secure secrets-management mechanism. Never expose credentials in application logs or error messages.



\## 6. SQL Injection Prevention

Avoid constructing SQL queries by concatenating untrusted user input. Use parameterized queries or prepared statements so that input values are treated as data rather than executable SQL.



\## 7. Error Logging

Log useful diagnostic information when errors occur, including relevant context, while avoiding sensitive information such as passwords, tokens, and personal data. Do not expose internal stack traces or confidential details to end users.



\## 8. Function Design

Keep functions focused on a single responsibility. Use meaningful variable and function names, avoid unnecessary complexity, and make function inputs and return values clear.



\## 9. Resource Management

Close files, database connections, and other resources after use. Prefer context managers where supported so resources are released even when exceptions occur.



\## 10. Testing and Edge Cases

Test normal inputs, empty inputs, boundary values, invalid data, and exceptional conditions. Include regression tests to verify that previously fixed defects do not reappear.



