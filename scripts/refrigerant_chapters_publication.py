"""Register the refrigerant chapters, diagrams, interactive comparisons and references."""

MANIFEST = 'provenance/platform-presentation.v349.json'
MANIFEST_SHA256 = 'b8f511e38629894abef9f568791ea54754f9b28380dd991145177eda607b3293'
PREDECESSOR = '8d7dd68080cccb28a7f22b6be42646e94be5f900'
PRESENTATION_ID = 'PLATFORM-REFRIGERANT-CHAPTERS-20270101-v349'
HTML_PATHS = ('topics/refrigerants/index.html',)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = (
    'topics/refrigerants/f115-f502.html',
    'topics/refrigerants/fridge-trials.html',
    'topics/refrigerants/hfc134a.html',
    'topics/refrigerants/lubricants.html',
    'topics/refrigerants/reader.css',
    'topics/refrigerants/reader.js',
    'topics/refrigerants/references.html',
    'topics/refrigerants/scheme-1.svg',
    'topics/refrigerants/scheme-2.svg',
    'topics/refrigerants/scheme-3.svg',
    'topics/refrigerants/scheme-4.svg',
)
V348_ADDITIONS = {
    'provenance/platform-presentation.v348.json': ('578b43bb33f8e180df5d0177726797be627fd652892e5a564bacf2090a24f91f', 28447),
    'scripts/home_panorama_v9_publication.py': ('406af711f54366c137feb207fa875ed372226ddf7961b6ad99a4fd4c9a25b7a5', 850),
}
