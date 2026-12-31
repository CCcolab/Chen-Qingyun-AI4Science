"""Register the original literature and archive access links for the PFtB topic."""

MANIFEST = 'provenance/platform-presentation.v345.json'
MANIFEST_SHA256 = '886e0bff88a7f99931a01d48b174f63525a0a3c4657a67ad7f3058d87eeafda1'
PREDECESSOR = '69ae96319cd91b960cb9a3a524f45f8079c3b7bb'
PRESENTATION_ID = 'PLATFORM-PFTB-ACCESS-20261231-v345'
HTML_PATHS = (
    'pftb/halides.html',
    'pftb/origins.html',
    'pftb/reactions.html',
    'pftb/references.html',
    'pftb/spectra.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V344_ADDITIONS = {
    'provenance/platform-presentation.v344.json': ('3b5781f39da898d1a42d42db8e8e82a7a6a2a100266efae4335abfffe5591e77', 120566),
    'scripts/pftb_chapters_publication.py': ('ae151e7f0eb252f1ca558c48676a8b1a7447002551757e115020d28fe6d64e23', 1145),
}
