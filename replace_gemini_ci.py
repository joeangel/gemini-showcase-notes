import os

def replace_in_file(filepath):
    try:
        with open(filepath, 'r') as f:
            content = f.read()
            
        old_content = content
        
        # CI/Action specific replacements
        content = content.replace('anthropics/claude-code-action', 'google/gemini-code-action')
        content = content.replace('anthropic_api_key', 'google_api_key')
        content = content.replace('ANTHROPIC_API_KEY', 'GOOGLE_API_KEY')
        content = content.replace('claude_args', 'gemini_args')
        content = content.replace('branch_prefix: claude/', 'branch_prefix: gemini/')
        content = content.replace('claude-opus-4-5-20251101', 'gemini-1.5-pro')
        
        # General replacements (Re-running these to catch any missed or newly reachable files)
        content = content.replace('.claude', '.gemini')
        content = content.replace('CLAUDE.md', 'GEMINI.md')
        content = content.replace('Claude Code', 'Gemini Code')
        content = content.replace('claude-code', 'gemini-code')
        content = content.replace('Claude', 'Gemini')
        content = content.replace('claude', 'gemini') 
        
        if content != old_content:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"Updated: {filepath}")
            
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

def main():
    # Explicitly walk .github
    for root, dirs, files in os.walk('.github'):
        for file in files:
            filepath = os.path.join(root, file)
            replace_in_file(filepath)

if __name__ == "__main__":
    main()
