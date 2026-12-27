"""What the parts of the pipeline share: neutral tools, no data and no findings, so a blind coder may read all of it.

    paths         the project root, and a path as it is written into outputs
    textnorm      the one rule for comparing a quote with its source
    stats         agreement, limits, intervals and sample sizes
    snapshot_io   fetching, hashes and the archive's manifest
    pdf_io        text of a PDF, from poppler only
    html_blocks   text of a web page or a record's HTML: by passage, by run, by line or by heading
    pack_quotes   checks of a decision pack's source-quotes.csv
    coding_check  checks of a coder's file against a scheme, and a record's passages to copy quotes from
    blind_audit   judges the list of files that a blind coder opened against a policy

A script is run by its path, also with python -I, which puts neither its folder nor the project on the module path. So a script
that uses this package says where the project is before it imports from it:

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from production.pipeline.common import stats

Standard library only, plus poppler for pdf_io.
"""
