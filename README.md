# gerador-danfse

Python library to generate a **DANFSe** (Documento Auxiliar da NFS-e) **single-page A4 PDF**
from a Brazilian NFS-e XML.

## Install

```bash
pip install gerador-danfse
```

## Usage (library)

```python
from gerador_danfse import generate_danfse_pdf

generate_danfse_pdf("invoice.xml", "danfse.pdf")
```

### Cancelled or replaced invoices

An NFS-e can be cancelled (*cancelada*) or replaced (*substituída*). Use the
`is_cancelada` / `is_substituida` flags to print a large light-gray diagonal stamp
(`CANCELADA` or `SUBSTITUIDA`) behind the DANFSe content:

```python
generate_danfse_pdf("invoice.xml", "danfse.pdf", is_cancelada=True)
generate_danfse_pdf("invoice.xml", "danfse.pdf", is_substituida=True)
```

Both flags default to `False`. An invoice can only be one of them: setting both to `True`
raises `ValueError("the invoice can be only CANCELADA or SUBSTITUIDA")`.

## Usage (CLI)

```bash
danfse generate invoice.xml danfse.pdf
```

Cancelled or replaced invoices (the two options cannot be used together):

```bash
danfse generate invoice.xml danfse.pdf --cancelada
danfse generate invoice.xml danfse.pdf --substituida
```

## Status

This is an initial minimal implementation:
- Reads an XML file
- Extracts a few common NFS-e fields (best-effort)
- Generates a simple PDF layout on A4

The codebase is organized in layers so it can evolve to full compliance with the official
DANFSe spec (layout blocks, QR Code, watermark, conditional sections, etc.).

