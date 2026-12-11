"""Make.fun competition entry: Bitcoin and AI 2027 prediction."""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY_TEXT = """Barring unforeseen regulatory crackdowns, autonomous AI agents will likely initiate over 10 percent of all Lightning Network microtransactions globally by December 2027."""

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Entry text length {len(ENTRY_TEXT)} exceeds MAX_CHARS {MAX_CHARS}"
    
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry_path = output_dir / 'entry.txt'
    entry_path.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_path.chmod(0o644)
    
    print(f"Entry written successfully. Length: {len(ENTRY_TEXT)}")
    print(f"Content: {ENTRY_TEXT}")

if __name__ == '__main__':
    main()
