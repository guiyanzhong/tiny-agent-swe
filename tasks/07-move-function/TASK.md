Move `slugify` from `utils.py` into `textfmt.py`, and update every import so the
public behaviour is unchanged. `utils.py` must not define `slugify` afterwards.
`python3 -m pytest -q` must pass.
