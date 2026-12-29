"""Keep one mobile scroll hint and show the measured membrane values first."""

MANIFEST = 'provenance/platform-presentation.v330.json'
MANIFEST_SHA256 = '5f9031ff468cd049e49b8f9c3de861f515f7dfafd29dc20c32f9e34fd8c506d3'
PREDECESSOR = '3f0d2071b64649b38fe59cc5a453ae7b0f00c922'
PRESENTATION_ID = 'PLATFORM-FLUOROKETONE-TABLE-20261229-v330'
HTML_PATHS = (
    'topics/early-fluoroketones/materials.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V329_ADDITIONS = {
    'provenance/platform-presentation.v329.json': ('a4b47e9f50adc00e5a55abbf8f623d54a9187f719c3668219ead0298ddbdcd93', 75809),
    'scripts/fluoroketone_evidence_publication.py': ('9ed8a9583d74b0d6bd9e067edad879ab3662321f09de96c215fb6c305afc2a60', 1260),
}
