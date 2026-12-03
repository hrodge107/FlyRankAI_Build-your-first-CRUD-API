## Build your first CRUD API

# Step 1: Ensure you have Python installed on your device 
https://www.python.org/

# Step 2: Have your own IDE where you can start coding
I used VS Code for this, and install official Python extensions
- Pylance
- Python
- Python Debugger
- Python Environments

# Step 3: Create virtual environment using this command from your project dir
python -m venv ./venv

# Step 4: Create virtual environment and run the commands in sequence, one at a time
venv/scripts/activate

pip install fastapi[all]
pip install scalar_fastapi

# Step 5: Ensure that the interpreter you used is the `python.exe` at the `\.venv\Scripts`
# If you are in VS Code Windows, you can use `CTRL SHIFT + P` and search `Select Python Interpreter`

# Step 6: Run the Program
To run: `fastapi dev main.py`


# PS: No AI tools were used to write code and docs :) 

