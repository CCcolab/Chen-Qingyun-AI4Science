"""Register F-53 source guides and separate plating and refrigerant illustrations."""

MANIFEST = 'provenance/platform-presentation.v301.json'
MANIFEST_SHA256 = 'bad87e8fe2d311cd2d3c723d5f506d2d910b0daf8e11ce928d59cdbf391b6afb'
PREDECESSOR = '5431355e34ae72b2622ab91a1f2e92365ce77a0a'
PRESENTATION_ID = 'PLATFORM-F53-ACCESS-20261226-v301'
HTML_PATHS = ('topics/f53/index.html', 'topics/f53/application.html', 'topics/f53/perspective.html', 'topics/f53/references.html')
CHANGED_FILES = set(('site/topics/f53/index.html', 'site/topics/f53/application.html', 'site/topics/f53/perspective.html', 'site/topics/f53/references.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ('assets/f53_scheme3_plating_application.svg', 'assets/f53_scheme4_refrigerants_and_environment.svg')
V300_ADDITIONS = {
    'provenance/platform-presentation.v300.json': ('2685d1cf02bd38411f8a0bed922f4cef12570ef9c39de3278c2385dd395e50e2', 267113),
    'scripts/f53_pages_publication.py': ('5e6adcfecba396316f12f7b21f39fd81862d331b4150ad5006ad10f987cab07d', 1101),
}
