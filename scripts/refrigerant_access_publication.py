"""Register the refrigerant bibliography and experimental attribution revision."""

MANIFEST = 'provenance/platform-presentation.v350.json'
MANIFEST_SHA256 = 'e3dd65ffb183a4c123d186ca3e55dd9cdc7ad2e3ac3da379fa347444a167da7e'
PREDECESSOR = '7169033e31b6d6cfb08869398dc9183db0a04978'
PRESENTATION_ID = 'PLATFORM-REFRIGERANT-ACCESS-20270101-v350'
HTML_PATHS = ('topics/refrigerants/f115-f502.html', 'topics/refrigerants/fridge-trials.html', 'topics/refrigerants/hfc134a.html', 'topics/refrigerants/index.html', 'topics/refrigerants/lubricants.html', 'topics/refrigerants/references.html')
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py', 'site/topics/refrigerants/reader.css'}
ADDED_SITE_PATHS = ()
V349_ADDITIONS = {
    'provenance/platform-presentation.v349.json': ('b8f511e38629894abef9f568791ea54754f9b28380dd991145177eda607b3293', 52649),
    'scripts/refrigerant_chapters_publication.py': ('3112ee25a844aba852e7589f1e5c0a100764325fd338664bcaa3fa72457f5a6d', 1244),
}
