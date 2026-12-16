"""Optimize chaptered video, narration and posters while retaining the original media."""

MANIFEST = 'provenance/platform-presentation.v266.json'
MANIFEST_SHA256 = '1f6f13255b3d35b44634d75ae7628f2683505af1784cfffbf2b0f7afef6dfb9b'
PREDECESSOR = '90708a49a499f52523368bff0bc67e09f9dcabaa'
PRESENTATION_ID = 'PLATFORM-AI-MEDIA-PLAYBACK-20261216-v266'
HTML_PATHS = ('research/media/index.html',)
CHANGED_FILES = set(('site/research/media/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ('research/media/chen-cover.webp', 'research/media/chen-lite.mp3', 'research/media/chen-lite.mp4', 'research/media/set-cover.webp', 'research/media/set-lite.mp3', 'research/media/set-lite.mp4')
V265_ADDITIONS = {
    'provenance/platform-presentation.v265.json': ('459503c5f702ca01ebb3914d736ba02a3cfe608268f2c91fd15c09e59146d3f1', 5598),
    'scripts/media_guide_publication.py': ('e15d2e9b42a8b7db93abf01dc3bce955e33463bb0089cc30303870bec1d39e08', 953),
}
