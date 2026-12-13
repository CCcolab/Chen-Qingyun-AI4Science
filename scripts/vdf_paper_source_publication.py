"""Register the original journal download correction for the VDF paper."""

MANIFEST = 'provenance/platform-presentation.v237.json'
MANIFEST_SHA256 = 'e0d25b3b07954cd49705667ffb831e3509511489643355eb71aca277205f82d2'
PREDECESSOR = '3e59db71d8f288e0b5e13bd2abb2389891755967'
PRESENTATION_ID = 'PLATFORM-VDF-PAPER-SOURCE-20261213-v237'
HTML_PATHS = ('topics/fluoromonomers/index.html',)
CHANGED_FILES = set(('site/topics/fluoromonomers/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V236_ADDITIONS = {
    'provenance/platform-presentation.v236.json': ('f4b92bf7913177bb149e13405e40d794262b3616695a65bb33f06be67520ae27', 9014),
    'scripts/vdf_paper_fold_publication.py': ('4a91411d49e6450f6c4b47eb818cf12f68b28fb810de327d63ae51f4007581e9', 790),
}
