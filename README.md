## Running the project
The project setup should be similar to what other courses in HU and uses Python with Django as does the template.
1. Setup a virtual environment `python -m venv .venv`
2. Initiate your virtual environment `source .venv/bin/activate`
  - You should have cubbli or any other linux distro installed. I don't remember how this works on Windows or Mac.
3. Install dependencies `python -m pip install -r requirements.txt`
  - The required packages are `django` and `requests`, but I froze the required package versions.
  - We could use poetry, but this is a mock project so `pip` is good enough.
4. On the first startup run `python manage.py migrate` to initiate the database.
5. Run the server with `python manage.py runserver`
  - By default the port is 8000, which is the default for django dev server.

