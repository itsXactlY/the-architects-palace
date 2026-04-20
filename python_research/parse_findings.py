import html2text
import re
import os

def html_to_text(html_file):
    with open(html_file, 'r') as f:
        html = f.read()
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.ignore_emphasis = True
    h.body_width = 0
    return h.handle(html)

def extract_sections(text, keyword, context_chars=3000):
    """Extract sections around keyword occurrences."""
    # Find all occurrences
    pattern = re.compile(re.escape(keyword), re.IGNORECASE)
    matches = list(pattern.finditer(text))
    
    sections = []
    for match in matches:
        start = max(0, match.start() - 200)
        end = min(len(text), match.end() + context_chars)
        section = text[start:end]
        # Clean up whitespace
        section = re.sub(r'\n{3,}', '\n\n', section)
        sections.append(section)
    return sections

def find_code_blocks(text):
    """Find indented code blocks (lines starting with 4 spaces)."""
    lines = text.split('\n')
    blocks = []
    current_block = []
    in_block = False
    
    for line in lines:
        if line.startswith('    ') or line.startswith('\t'):
            in_block = True
            current_block.append(line.strip())
        else:
            if in_block and current_block:
                blocks.append('\n'.join(current_block))
                current_block = []
            in_block = False
    if current_block:
        blocks.append('\n'.join(current_block))
    return blocks

# Process each topic
topics = {
    'typing': ['TypeAlias', 'TypeGuard', 'ParamSpec', 'TypeVarTuple', 'type statement', 'PEP 695'],
    'protocols': ['Protocol', 'runtime_checkable', 'structural subtyping'],
    'dataclasses': ['frozen', 'slots', '__post_init__', 'field', 'validator'],
    'async': ['TaskGroup', 'async with', 'async for', 'async generator', 'asyncio.run'],
    'errors': ['Exception', 'custom exception', 'exception hierarchy', 'raise', 'finally'],
    'testing': ['fixture', 'parametrize', 'hypothesis', 'property-based', 'pytest.raises'],
    'packaging': ['pyproject.toml', 'src layout', 'setuptools', 'build', 'install'],
    'logging': ['structlog', 'JSON', 'format', 'handler', 'logger'],
    'config': ['Settings', 'env', 'environment variable', 'pydantic_settings'],
    'api': ['FastAPI', 'router', 'dependency', 'pagination', 'response model'],
}

findings = []

for topic, keywords in topics.items():
    html_file = f'sources/{topic}_0.html'
    if not os.path.exists(html_file):
        continue
    print(f'\nProcessing {topic}...')
    text = html_to_text(html_file)
    
    for keyword in keywords:
        sections = extract_sections(text, keyword)
        if sections:
            # Take first meaningful section
            section = sections[0]
            # Extract code blocks from this section
            code_blocks = find_code_blocks(section)
            code_example = code_blocks[0] if code_blocks else None
            
            # Clean up section text for display
            clean_section = re.sub(r'\s+', ' ', section).strip()
            # Limit length
            if len(clean_section) > 500:
                clean_section = clean_section[:500] + '...'
            
            finding = {
                'topic': topic,
                'keyword': keyword,
                'section': clean_section,
                'code_example': code_example,
                'source': html_file,
            }
            findings.append(finding)
            print(f'  Found: {keyword}')

print(f'\nTotal findings: {len(findings)}')
# Save findings for later use
import json
with open('findings.json', 'w') as f:
    json.dump(findings, f, indent=2)
