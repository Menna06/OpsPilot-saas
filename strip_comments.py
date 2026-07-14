import os
import re

def strip_comments(directory):
    for root, dirs, files in os.walk(directory):
        if 'venv' in dirs:
            dirs.remove('venv')
        if '.venv' in dirs:
            dirs.remove('.venv')
        if 'alembic' in dirs:
            dirs.remove('alembic')
            
        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r') as f:
                    lines = f.readlines()
                
                new_lines = []
                for line in lines:
                    if re.match(r'^\s*#', line):
                        continue
                    
                    new_lines.append(line)
                
                content = "".join(new_lines)
                content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
                
                with open(filepath, 'w') as f:
                    f.write(content)

if __name__ == '__main__':
    strip_comments('/Users/mennatarek/.gemini/antigravity/scratch/opspilot')
