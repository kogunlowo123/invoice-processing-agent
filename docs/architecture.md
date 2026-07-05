# Invoice Processing Agent Architecture

Invoice processing agent that extracts data from invoices using OCR and AI, validates against purchase orders, routes for approval, detects duplicates, and posts to accounting systems.

## Domain Tools

- **extract_invoice_data**: Extract structured data from invoice document using OCR/AI
- **match_purchase_order**: Match invoice line items against purchase order
- **detect_duplicate**: Check if invoice is a duplicate of an existing entry
- **route_for_approval**: Route invoice for approval based on amount and department
- **post_to_ledger**: Post approved invoice to general ledger