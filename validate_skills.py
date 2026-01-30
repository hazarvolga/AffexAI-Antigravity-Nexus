import os
import re
from collections import defaultdict

SKILLS_DIR = ".agent/skills"

def parse_frontmatter(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
            if match:
                fm_text = match.group(1)
                data = {}
                for line in fm_text.split('\n'):
                    if ':' in line:
                        key, val = line.split(':', 1)
                        data[key.strip()] = val.strip()
                return data
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    return None

def validate_skills():
    print(f"Scanning skills in {OS_SKILLS_DIR}...")
    
    skills_by_name = defaultdict(list)
    skills_by_description = defaultdict(list)
    malformed_files = []
    
    files = []
    for root, dirs, filenames in os.walk(OS_SKILLS_DIR):
        for filename in filenames:
            if filename == 'SKILL.md':
                files.append(os.path.join(root, filename))
    
    total_files = len(files)
    print(f"Found {total_files} SKILL.md files.")

    for file_path in files:
        data = parse_frontmatter(file_path)
        
        filename = os.path.relpath(file_path, OS_SKILLS_DIR)
        
        if not data:
            malformed_files.append(filename)
            continue
            
        skill_name = data.get('name', 'UNKNOWN')
        description = data.get('description', 'UNKNOWN')
        
        # Track by internal name
        skills_by_name[skill_name].append(filename)
        
        # Track by description (heuristic for duplicates)
        if description != 'UNKNOWN':
            # rudimentary normalization
            norm_desc = description.strip().lower()[:100] 
            skills_by_description[norm_desc].append(filename)

    # Report Findings
    conflicts_found = 0
    
    print("\n--- VALIDATION REPORT ---")
    
    if malformed_files:
        print(f"\n[!] Found {len(malformed_files)} files with invalid frontmatter:")
        for f in malformed_files[:5]: print(f"  - {f}")
        if len(malformed_files) > 5: print(f"  ...and {len(malformed_files)-5} more.")
        conflicts_found += len(malformed_files)

    duplicate_names = {k: v for k, v in skills_by_name.items() if len(v) > 1}
    if duplicate_names:
        print(f"\n[!] Found {len(duplicate_names)} duplicate skill names (Internal YAML name collision):")
        for name, filenames in list(duplicate_names.items())[:10]:
            print(f"  - Name '{name}' used in: {', '.join(filenames)}")
        if len(duplicate_names) > 10: print(f"  ...and {len(duplicate_names)-10} more.")
        conflicts_found += len(duplicate_names)

    # Check for potential content updates/duplicates
    # Just checking logic conflicts is hard, but name collision is the biggest system risk
    
    if conflicts_found == 0:
        print("\n[OK] No direct conflicts found. The system architecture handles unique filenames correctly.")
    else:
        print(f"\n[WARNING] Found {conflicts_found} potential issues that should be resolved.")

# Path adjustment for script execution
OS_SKILLS_DIR = "/Users/hazarekiz/Projects/httpdocs/AffexAI-Skill/.agent/skills"
validate_skills()
