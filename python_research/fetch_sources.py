import urllib.request
import os
import time

sources = {
    'typing': [
        'https://docs.python.org/3/library/typing.html',
        'https://typing.readthedocs.io/en/latest/',
    ],
    'protocols': [
        'https://peps.python.org/pep-0544/',
        'https://docs.python.org/3/library/typing.html#protocols',
    ],
    'dataclasses': [
        'https://docs.python.org/3/library/dataclasses.html',
    ],
    'async': [
        'https://docs.python.org/3/library/asyncio-task.html',
        'https://docs.python.org/3/library/asyncio-contextvars.html',
    ],
    'errors': [
        'https://docs.python.org/3/tutorial/errors.html',
    ],
    'testing': [
        'https://docs.pytest.org/en/stable/',
        'https://docs.pytest.org/en/stable/fixture.html',
        'https://docs.pytest.org/en/stable/parametrize.html',
    ],
    'packaging': [
        'https://packaging.python.org/en/latest/',
        'https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html',
    ],
    'logging': [
        'https://docs.python.org/3/library/logging.html',
    ],
    'config': [
        'https://docs.pydantic.dev/latest/concepts/pydantic_settings/',
    ],
    'api': [
        'https://fastapi.tiangolo.com/tutorial/',
    ],
}

os.makedirs('sources', exist_ok=True)

for topic, urls in sources.items():
    for i, url in enumerate(urls):
        filename = f'sources/{topic}_{i}.html'
        if os.path.exists(filename):
            print(f'Skipping {filename}')
            continue
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as response:
                content = response.read().decode('utf-8', errors='ignore')
            with open(filename, 'w') as f:
                f.write(content)
            print(f'Downloaded {url} -> {filename}')
            time.sleep(1)  # Be polite
        except Exception as e:
            print(f'Error fetching {url}: {e}')

print('Done fetching.')
