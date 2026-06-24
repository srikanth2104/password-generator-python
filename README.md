# Password Generator

## Project Description

A Python-based command-line application that generates secure random passwords using letters, numbers, and special characters. Generated passwords are automatically saved to a local text file for future reference.

## Features

* Secure password generation using the `secrets` module
* Custom password length
* Input validation
* Automatic password storage in `passwords.txt`
* Exception handling for file operations
* Generate multiple passwords in a single session

## Technologies Used

* Python 3

## How to Run

```bash
python password_generator.py
```

## Example Output

```text
Enter password length to generate: 12

Generated Password: A@7kL!9pQ#2x

Passwords saved successfully.
```

## Future Improvements

* Allow users to choose character types
* Copy password to clipboard
* Password strength indicator
* GUI version using Tkinter
* Export passwords to CSV
