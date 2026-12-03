"""Register the three chapters of the honors and academic impact page."""

MANIFEST = 'provenance/platform-presentation.v136.json'
MANIFEST_SHA256 = 'd7ac86e0002495258148574a2cb53485370283bf079da04bde4c28b19329f1aa'
PREDECESSOR = '8006ae723f62540d291e9975f113ba635d1152c1'
PRESENTATION_ID = 'PLATFORM-HONORS-CHAPTERS-20261203-v136'
HTML_PATHS = ('index.html', 'achievements/index.html', 'achievements/citations/index.html')
CHANGED_FILES = {
    'site/index.html',
    'site/achievements/index.html',
    'site/achievements/citations/index.html',
    'scripts/story_sources_publication.py',
}
V135_ADDITIONS = {
    'provenance/platform-presentation.v135.json': ('26848ee9b9b58c7c13c23d8fec5bc42e99e0b566b797c78058b4ce66906fed55', 47271),
    'scripts/honors_citation_archive_publication.py': ('1b677e4fe4e17d3d9aee110ac9214b116fce78baa9046eb69608a724dacfdd59', 970),
}
