import css_pydantic

import pydantic_css


def test_alias_uses_the_canonical_models_and_helpers():
    for name in css_pydantic.__all__:
        assert getattr(pydantic_css, name) is getattr(css_pydantic, name)
    assert pydantic_css.stylesheet(css_pydantic.rule("p", display="grid")) == "p{display:grid;}"
