"""Token counting for prompt budgeting."""

import tiktoken


def count_tokens(text: str, encoding_name: str = "o200k_base") -> int:
    """Count tokens in `text`. tiktoken downloads the encoding on first use."""
    return len(tiktoken.get_encoding(encoding_name).encode(text, disallowed_special=()))
