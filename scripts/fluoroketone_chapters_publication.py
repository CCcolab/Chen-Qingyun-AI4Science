"""Register the hexafluoroacetone chapters, diagrams and historical references."""

MANIFEST = 'provenance/platform-presentation.v327.json'
MANIFEST_SHA256 = 'e974748b885e70c22b1cf4feae042efbcfd74891ce11dfeeef2ef1e9a6e5b60a'
PREDECESSOR = '1b32fd3bd24f05d83aec120eab336c28d7d572a9'
PRESENTATION_ID = 'PLATFORM-FLUOROKETONE-CHAPTERS-20261229-v327'
HTML_PATHS = (
    'topics/early-fluoroketones/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'scripts/render_a01_progress.py', 'scripts/a01_progress_v2.py', 'scripts/verify_online.py'}
ADDED_SITE_PATHS = ('topics/early-fluoroketones/bisphenol.html', 'topics/early-fluoroketones/carbonyl.html', 'topics/early-fluoroketones/materials.html', 'topics/early-fluoroketones/progress.html', 'topics/early-fluoroketones/reader.css', 'topics/early-fluoroketones/reader.js', 'topics/early-fluoroketones/references.html', 'topics/early-fluoroketones/scheme-1.svg', 'topics/early-fluoroketones/scheme-2.svg', 'topics/early-fluoroketones/scheme-3.svg', 'topics/early-fluoroketones/scheme-4.svg', 'topics/early-fluoroketones/structures.html')
V326_ADDITIONS = {
    'provenance/platform-presentation.v326.json': ('33d83977effff0daeb2ac5adebb4626ad26b51d657bbcffec2796d1e84c1c650', 65445),
    'scripts/achievement_evidence_links_publication.py': ('9580045693cb419c39f30f251df5f1864763a572ef1de75afecb778c66531735', 1513),
}
