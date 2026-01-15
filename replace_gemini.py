import os

def replace_in_file(filepath):
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Case specific replacements first
        new_content = content.replace('.claude', '.gemini')
        new_content = new_content.replace('CLAUDE.md', 'GEMINI.md')
        new_content = new_content.replace('Claude Code', 'Gemini Code')
        new_content = new_content.replace('claude-code', 'gemini-code')
        
        # General replacements
        new_content = new_content.replace('Claude', 'Gemini')
        new_content = new_content.replace('claude', 'gemini') # lowercase, use with caution but necessary for paths/commands
        
        # Fix potential over-correction if any (e.g., specific URLs that must stay claude? Unlikely in this showcase)
        
        if content != new_content:
            with open(filepath, 'w') as f:
                f.write(new_content)
            print(f"Updated: {filepath}")
            
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

def main():
    for root, dirs, files in os.walk('.'):
        if '.git' in root:
            continue
        
        for file in files:
            if file.endswith('.py'): continue # Skip self
            filepath = os.path.join(root, file)
            replace_in_file(filepath)

if __name__ == "__main__":
    main()
