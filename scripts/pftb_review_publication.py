"""Register the PFtB scientific review, figures and literature access updates."""

MANIFEST = 'provenance/platform-presentation.v346.json'
MANIFEST_SHA256 = 'e11da0635e9901d7dcba85e623745653d4127023f6c8b03f633944f360e87ab9'
PREDECESSOR = 'bf8f32677d7ebba25f4a0ff4c0259e2fafbf31a5'
PRESENTATION_ID = 'PLATFORM-PFTB-REVIEW-20261231-v346'
HTML_PATHS = (
    'pftb/halides.html',
    'pftb/index.html',
    'pftb/origins.html',
    'pftb/reactions.html',
    'pftb/references.html',
    'pftb/spectra.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
    'site/pftb/reader.js',
    'site/pftb/refs.css',
    'site/pftb/scheme-1.svg',
    'site/pftb/scheme-2.svg',
}
ADDED_SITE_PATHS = ()
V345_ADDITIONS = {
    'provenance/platform-presentation.v345.json': ('886e0bff88a7f99931a01d48b174f63525a0a3c4657a67ad7f3058d87eeafda1', 25618),
    'scripts/pftb_access_publication.py': ('39046d5755e2f190eb370f200a684798ac569cfdacc311f36ec49c4aad9c62ea', 875),
}
