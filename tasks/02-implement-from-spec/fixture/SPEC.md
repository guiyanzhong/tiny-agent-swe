# `parse_duration`

`parse_duration(text: str) -> int` turns a duration string into whole seconds.

Grammar — surrounding whitespace is ignored, unit letters are case-insensitive:

    duration := part+
    part     := <positive integer><unit letter>

| unit | seconds |
|------|---------|
| `d`  | 86400   |
| `h`  | 3600    |
| `m`  | 60      |
| `s`  | 1       |

Examples:

    45s     -> 45
    1h30m   -> 5400
    2d      -> 172800

Anything that does not match the grammar (empty string, unknown unit, number with no unit,
unit with no number, a zero or fractional number) raises `ValueError`.
