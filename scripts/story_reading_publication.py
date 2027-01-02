"""Register public source alternatives and citation details for the story collection for v357."""

MANIFEST = 'provenance/platform-presentation.v357.json'
MANIFEST_SHA256 = '722599d690c66b833cd5129bc06042d847408be22147664feb0bfaeae56e3418'
PREDECESSOR = '8c4f2ba29d83f31fa41783fd9a5ddb45417fd6de'
PRESENTATION_ID = 'PLATFORM-STORY-READING-20270102-v357'
HTML_PATHS = (
    'people/stories/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {
    'scripts/story_sources_publication.py',
}
ADDED_SITE_PATHS = ()
V356_ADDITIONS = {
    'provenance/platform-presentation.v356.json': ('603ff43a98770670e95c7621827cc86a4eb91cbe66fc9c22efe381b90754cc6f', 102010),
    'scripts/story_center_publication.py': ('88328fe466e97fd5f5ef4cf9cd0bc24567a2e9e9924ec80097ffa542098bc5ec', 815),
}
