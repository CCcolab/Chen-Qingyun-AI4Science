"""Register chronological presentation and verified sources on the citation archive page."""

MANIFEST = 'provenance/platform-presentation.v144.json'
MANIFEST_SHA256 = '42a2a773636d2c5fb398f218981f8987bc24e3797489d2de2fb73d1097205952'
PREDECESSOR = 'eb75ec31be5bf8d9be076acb22812ff7b62d49a1'
PRESENTATION_ID = 'PLATFORM-CITATION-CHRONOLOGY-20261203-v144'
HTML_PATHS = ('achievements/citations/index.html',)
CHANGED_FILES = {
    'site/achievements/citations/index.html',
    'scripts/story_sources_publication.py',
}
V143_ADDITIONS = {
    'provenance/platform-presentation.v143.json': ('89147c83a75ad78cac5537c72dd80ae03c77c34925d5925c75a9c0785089ca80', 14714),
    'scripts/echo_chronology_publication.py': ('77505edab1a922cfca650d46e3349f5d54b53b2646e4c568961604e987efcb27', 776),
}
