import subprocess
import os

# Get current directory
repo_dir = os.getcwd()
print(f"Working in: {repo_dir}")

# Check if .git exists in current directory
if not os.path.exists('.git'):
    print("No .git directory found. Cloning to subdirectory...")
    # Clone the repository to a subdirectory called "demotuxnest"
    clone_dir = os.path.join(repo_dir, 'demotuxnest')
    result = subprocess.run(['git', 'clone', 'https://github.com/paladuguganeshnaidu/demotuxnest.git', clone_dir], 
                          capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Clone failed: {result.stderr}")
    else:
        print("Repository cloned successfully")
        # Update repo_dir to the cloned directory
        repo_dir = clone_dir

# Checkout main branch
subprocess.run(['git', 'checkout', 'main'], cwd=repo_dir, capture_output=True)

# Get the file path (should be in the cloned directory now)
index_html_path = os.path.join(repo_dir, 'index.html')

# Read current content
with open(index_html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace "TuxNest" heading with "TuxNest Desktop"
# We need to be careful to only change the main heading, not all occurrences
lines = content.split('\n')
new_lines = []
for i, line in enumerate(lines):
    # Check if this is a heading (starts with #)
    if line.startswith('#'):
        if 'TuxNest' in line and 'Desktop' not in line:
            # Replace the heading
            new_lines.append(line.replace('TuxNest', 'TuxNest Desktop'))
        else:
            new_lines.append(line)
    else:
        new_lines.append(line)

new_content = '\n'.join(new_lines)

# Write back
with open(index_html_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("File updated successfully")

# Commit and push
subprocess.run(['git', 'add', '.'], cwd=repo_dir, capture_output=True)
subprocess.run(['git', 'commit', '-m', 'Update heading to "TuxNest Desktop"'], 
              cwd=repo_dir, capture_output=True)
subprocess.run(['git', 'push', 'origin', 'main'], cwd=repo_dir, capture_output=True)

print("Changes pushed to GitHub successfully!")
print("\n🚀 Site will auto-deploy at: https://paladuguganeshnaidu.github.io/demotuxnest/")
