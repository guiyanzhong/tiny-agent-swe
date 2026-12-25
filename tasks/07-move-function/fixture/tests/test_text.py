from utils import slugify
from textfmt import title


def test_slugify():
    assert slugify("Hello World") == "hello-world"


def test_title():
    assert title("hello world") == "Hello World"
