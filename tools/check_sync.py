"""Check that content/vi and content/en have the same structure.

Compares, file by file:
  - the set of .tex files,
  - the number of \\section / \\subsection / \\subsubsection,
  - the \\label keys (they must be identical so \\ref works the same in both versions).

Usage (from DACN_report/):  python tools/check_sync.py
Exit code 1 if anything differs.
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
HEADING = re.compile(r'\\(section|subsection|subsubsection)\*?\{')
LABEL = re.compile(r'\\label\{([^}]*)\}')


def scan(lang):
    base = os.path.join(ROOT, lang)
    result = {}
    for dirpath, _, files in os.walk(base):
        for name in files:
            if not name.endswith('.tex'):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, base).replace('\\', '/')
            text = open(path, encoding='utf-8').read()
            # Ignore commented-out lines
            text = '\n'.join(line.split('%', 1)[0] for line in text.splitlines())
            levels = [m.group(1) for m in HEADING.finditer(text)]
            result[rel] = {
                'section': levels.count('section'),
                'subsection': levels.count('subsection'),
                'subsubsection': levels.count('subsubsection'),
                'labels': sorted(LABEL.findall(text)),
            }
    return result


def main():
    vi, en = scan('vi'), scan('en')
    problems = []
    for rel in sorted(set(vi) - set(en)):
        problems.append(f'only in vi : {rel}')
    for rel in sorted(set(en) - set(vi)):
        problems.append(f'only in en : {rel}')
    for rel in sorted(set(vi) & set(en)):
        for key in ('section', 'subsection', 'subsubsection', 'labels'):
            if vi[rel][key] != en[rel][key]:
                problems.append(f'{rel}: {key} differs (vi={vi[rel][key]}, en={en[rel][key]})')

    # Front matter differs on purpose between the two versions.
    allowed = {
        'only in vi : 0_Front_Matter/Summary.tex',
        'only in en : 0_Front_Matter/Abstract.tex',
    }
    problems = [p for p in problems if p not in allowed]

    if problems:
        print('content/vi and content/en are OUT OF SYNC:')
        for p in problems:
            print('  -', p)
        sys.exit(1)
    print(f'OK: {len(vi)} files, same structure and labels in vi and en.')


if __name__ == '__main__':
    main()
