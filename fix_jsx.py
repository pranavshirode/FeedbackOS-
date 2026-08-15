import os

def fix_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Remove backslashes before ${
    new_content = content.replace(r'\${', '${')
    # Also replace backslash before backticks
    new_content = new_content.replace(r'\`', '`')
    
    if new_content != content:
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"Fixed {filepath}")

for root, _, files in os.walk('frontend/src'):
    for file in files:
        if file.endswith('.jsx'):
            fix_file(os.path.join(root, file))
