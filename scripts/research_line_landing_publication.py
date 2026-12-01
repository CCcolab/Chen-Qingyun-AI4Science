"""Record the dedicated A06 and A08 website landing pages."""

MANIFEST = 'provenance/platform-presentation.v124.json'
MANIFEST_SHA256 = '24339f9ca3b63c9e469856d06a6416d8fef5f076fe5a8a31dac4858a288b9b20'
PREDECESSOR = 'cd41f629e1e2ad36337f6b951f3ec1bbb066ccbc'
PRESENTATION_ID = 'PLATFORM-RESEARCH-LINE-LANDING-20261201-v124'
HTML_PATHS = (
    'achievements/index.html',
    'index.html',
    'topics/index.html',
)
ADDED_HTML_PATHS = ('topics/a06/index.html', 'topics/a08/index.html')
CHANGED_FILES = {
    'scripts/check_navigation.py',
    'scripts/story_sources_publication.py',
    'site/achievements/index.html',
    'site/index.html',
    'site/topics/index.html',
}
V123_ADDITIONS = {
    'provenance/platform-presentation.v123.json': ('6a7457f138662944764015bc93a2df20a8780eab5a4f39d12370a8bd338396a3', 83286),
    'scripts/research_line_topic_entries_publication.py': ('e81b899461a7cde497e82502e2e2fcb5cc68d98630c515dcc613a6bcf4811991', 1202),
}
