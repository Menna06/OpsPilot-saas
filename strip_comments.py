import os
import re

def strip_comments(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r') as f:
                    lines = f.readlines()
                
                new_lines = []
                for line in lines:
                    # Skip full-line comments
                    if re.match(r'^\s*#', line):
                        continue
                    
                    # Strip specific inline comments
                    replacements = [
                        ' # Wristband expires in 1 hour!',
                        ' # For Stripe integration later',
                        '  # Pydantic will automatically verify this is a valid email!',
                        ' # We save the GIBBERISH to the database, not the real password!',
                        '       # Hardcode them as the boss',
                        '    # Link them to the company we just made',
                        ' # The VIP Bouncer Checkpoint!',
                        ' # Security Checkpoint',
                        ' # In production, we restrict this to exactly the frontend URL'
                    ]
                    
                    for r in replacements:
                        line = line.replace(r, '')
                        
                    new_lines.append(line)
                
                # Remove extra blank lines caused by deleting comment blocks
                content = "".join(new_lines)
                content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
                
                with open(filepath, 'w') as f:
                    f.write(content)

if __name__ == '__main__':
    strip_comments('/Users/mennatarek/.gemini/antigravity/scratch/opspilot/app')
