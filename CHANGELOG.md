# Changelog

## 1.1.0

### Added
- `generate_danfse_pdf` accepts two new keyword-only flags, `is_cancelada` and `is_substituida`
  (both default to `False`). When one of them is `True`, a large light-gray diagonal stamp
  (`CANCELADA` or `SUBSTITUIDA`) is drawn behind the DANFSe content.
- Passing `is_cancelada=True` and `is_substituida=True` together raises
  `ValueError("the invoice can be only CANCELADA or SUBSTITUIDA")`.
- CLI: new mutually exclusive options `--cancelada` and `--substituida` for `danfse generate`.

### Fixed
- The `danfse` console script pointed to the old `danfse.cli` module and failed with
  `ModuleNotFoundError: No module named 'danfse'`. It now points to `gerador_danfse.cli:main`.
- Restored `gerador_danfse/rules/catalog/data/xsd_descriptions.json` to the repository; it was
  excluded by the `data/` rule in `.gitignore`, which broke PDF generation from a fresh checkout.

## 0.1.0
- Initial project scaffold (XML → domain → PDF) with CLI and tests.
