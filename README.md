# pydantic-css

Alias for css-pydantic

[![Build Status](https://github.com/tkp-aliases/pydantic-css/actions/workflows/build.yaml/badge.svg?branch=main&event=push)](https://github.com/tkp-aliases/pydantic-css/actions/workflows/build.yaml)
[![codecov](https://codecov.io/gh/tkp-aliases/pydantic-css/branch/main/graph/badge.svg)](https://codecov.io/gh/tkp-aliases/pydantic-css)
[![License](https://img.shields.io/github/license/tkp-aliases/pydantic-css)](https://github.com/tkp-aliases/pydantic-css)
[![PyPI](https://img.shields.io/pypi/v/pydantic-css.svg)](https://pypi.python.org/pypi/pydantic-css)

## Installation

`pip install pydantic-css` installs [css-pydantic](https://github.com/1kbgz/css-pydantic).
Use `css_pydantic` in new code. Both imports expose the same Python objects.

```python
from css_pydantic import rule
from pydantic_css import rule as alias

assert alias is rule
```

> [!NOTE]
> This library was generated using [copier](https://copier.readthedocs.io/en/stable/) from the [Base Python Project Template repository](https://github.com/python-project-templates/base).
