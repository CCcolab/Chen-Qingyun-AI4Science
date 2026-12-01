"""Record the requested homepage links without the temporary A06 and A08 overview pages."""

MANIFEST = 'provenance/platform-presentation.v126.json'
MANIFEST_SHA256 = '3dbe46280b17d139beee0d65f9e15a1a783d9f89452846923e6187939dafec0d'
PREDECESSOR = 'cd41f629e1e2ad36337f6b951f3ec1bbb066ccbc'
PRESENTATION_ID = 'PLATFORM-HOME-TOPIC-LINKS-CLEANUP-20261201-v126'
HTML_PATHS = (
    'index.html',
)
CHANGED_FILES = {
    'scripts/check_navigation.py',
    'scripts/story_sources_publication.py',
    'site/index.html',
}
V123_ADDITIONS = {
    'provenance/platform-presentation.v123.json': ('6a7457f138662944764015bc93a2df20a8780eab5a4f39d12370a8bd338396a3', 83286),
    'scripts/research_line_topic_entries_publication.py': ('e81b899461a7cde497e82502e2e2fcb5cc68d98630c515dcc613a6bcf4811991', 1202),
}
