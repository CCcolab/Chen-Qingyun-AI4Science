"""Record the fluoroketone map, four illustrated chapters and source evidence."""

MANIFEST = 'provenance/platform-presentation.v329.json'
MANIFEST_SHA256 = 'a4b47e9f50adc00e5a55abbf8f623d54a9187f719c3668219ead0298ddbdcd93'
PREDECESSOR = '43ac6a37ea63930873ef4881f8b740194dc67520'
PRESENTATION_ID = 'PLATFORM-FLUOROKETONE-EVIDENCE-20261229-v329'
HTML_PATHS = (
    'index.html',
    'topics/early-fluoroketones/bisphenol.html',
    'topics/early-fluoroketones/carbonyl.html',
    'topics/early-fluoroketones/index.html',
    'topics/early-fluoroketones/materials.html',
    'topics/early-fluoroketones/references.html',
    'topics/early-fluoroketones/structures.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'site/topics/early-fluoroketones/scheme-1.svg', 'site/topics/early-fluoroketones/scheme-2.svg', 'site/topics/early-fluoroketones/scheme-3.svg', 'site/topics/early-fluoroketones/scheme-4.svg'}
ADDED_SITE_PATHS = ()
V328_ADDITIONS = {
    'provenance/platform-presentation.v328.json': ('0848eac76efe1606bc91f65acd36aafe2580827b005fa46ecd4366a8d6adbbfc', 30579),
    'scripts/fluoroketone_readings_publication.py': ('c6c0907034dc75b36775724efabbee46105addb3950fe741757af0d02c444273', 855),
}
