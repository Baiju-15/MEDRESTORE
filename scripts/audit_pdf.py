#!/usr/bin/env python3
"""Offline structural PDF audit; requires PyMuPDF. Never certifies visual/source fidelity."""
import argparse, hashlib, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf', type=Path)
    p.add_argument('--expected-pages', required=True, type=int)
    p.add_argument('--out-dir', required=True, type=Path)
    p.add_argument('--dpi', type=int, default=160)
    a = p.parse_args()
    if a.expected_pages < 1 or not 72 <= a.dpi <= 300:
        p.error('expected pages must be positive; dpi must be 72–300')
    a.out_dir.mkdir(parents=True, exist_ok=True)
    report = {'file': str(a.pdf), 'expected_pages': a.expected_pages, 'pages': [], 'failures': [], 'scope': 'Structural/render checks only; human or model visual, content and source provenance verification still required.'}
    try:
        import fitz
        data = a.pdf.read_bytes()
        report.update(size_bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        if not data.startswith(b'%PDF-'):
            report['failures'].append('Missing PDF signature')
        with fitz.open(stream=data, filetype='pdf') as doc:
            if doc.needs_pass:
                raise ValueError('PDF is encrypted and cannot be opened without a password')
            report['actual_pages'] = len(doc)
            if len(doc) != a.expected_pages:
                report['failures'].append('Page count mismatch')
            for i, page in enumerate(doc, 1):
                entry = {'page': i, 'size_pt': [round(page.rect.width, 2), round(page.rect.height, 2)]}
                report['pages'].append(entry)
                try:
                    entry['text_chars'] = len(page.get_text().strip())
                    entry['image_instances'] = len(page.get_image_info())
                    pix = page.get_pixmap(dpi=a.dpi, colorspace=fitz.csRGB, alpha=False)
                    path = a.out_dir / f'page-{i:03d}.png'
                    pix.save(str(path))
                    entry['render'] = str(path)
                    entry['render_px'] = [pix.width, pix.height]
                    entry['blank_suspected'] = pix.color_count() == 1
                    if entry['blank_suspected']:
                        report['failures'].append(f'Page {i}: uniform render (suspected blank)')
                    if entry['text_chars'] == 0:
                        entry['note'] = 'No selectable text detected; check whether intentional or scan fallback.'
                except Exception as e:
                    report['failures'].append(f'Page {i}: render/extraction failed: {e}')
    except Exception as e:
        report['failures'].append(f'PDF audit could not complete: {e}')
    report['structural_status'] = 'FAIL' if report['failures'] else 'PASS'
    report['visual_content_provenance_status'] = 'NOT VERIFIED BY SCRIPT'
    result = a.out_dir / 'audit.json'
    result.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))
    return 1 if report['failures'] else 0

if __name__ == '__main__':
    sys.exit(main())
