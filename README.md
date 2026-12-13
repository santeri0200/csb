# Cyber Security Base 2026 project

## Used vulnerabilities
The vulnerabilities used in this project are the recommended OWASP 2021; (1) Broken Access Control, (2) Cryptographic Failures, (3) Injection, (4) Identification and Authentication Failures, (5) Security Logging and Monitoring Failures.

[`screenshots`](./screenshots/)

These have been implemented as following;
1. Broken Access Control
  - The client is allowed to define the receiver of messages in the message view. The user is only validated as having to exist in the database.
    - The fix would be to use the user in the session and forget the path param all together.
2. Cyptographic Failures
  - The simplest way to implement this is to have weak hashing algorithm. Here the default password hasher was replaced with MD5 hasher. MD5 is known to be weak hashing function. Along side the multiple collision attacks, the entire space can be run through in matter of seconds  or at the very least in matter of minutes with modern GPUs.
    - Just use standard hashers and maybe in the future opt for post-quantum ones.
3. Injection
  - Here I side stepped the ORM completely and executed a template literal instead.
    - Don't use template literals or at least sanitize them.
4. Identification and Authentication Failures
  - The client is trusted to state who is sending the message.
    - Like in the 1st vulnerability the client is trusted, which is not good. Just use the session users.
5. Security Logging and Monitoring Failures
  - Only successful actions are logged
    - There is to follow if someone is performing an attack on the server and guessing the passwords or distilling usernames out of the system

The difference between 1st and 4th vulnerabilities is that the 1st provides ACCESS where it shouldn't and 4th accepts forged identification. This should be wide enough gap to have similar issues in the mock project.

## Running the project
The project setup should be similar to what other courses in HU and uses Python with Django as does the template.
1. Setup a virtual environment `python -m venv .venv`
2. Initiate your virtual environment (linux) `source .venv/bin/activate`, (windows) `.venv\Scripts\activate`
  - This project pretty much follows the default templete so gl. Also you should probably have cubbli or any other linux distro installed.
3. Install dependencies `python -m pip install -r requirements.txt`
  - The required packages are `django` and `requests`, but I froze the required package versions.
  - We could use poetry, but this is a mock project so `pip` is good enough.
4. On the first startup run `python manage.py migrate` to initiate the database.
5. Run the server with `python manage.py runserver`
  - By default the port is 8000, which is the default for django dev server.

