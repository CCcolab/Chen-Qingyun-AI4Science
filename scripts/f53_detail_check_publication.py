"""Check the F-53 account and align homepage links with the topic."""

MANIFEST = 'provenance/platform-presentation.v200.json'
MANIFEST_SHA256 = '4bdcd705564d39b522b9a45e3be20afd78051c798d5be90b8695cbe7b0ba9e84'
PREDECESSOR = 'd6e1f52fb31259734c6e6e5f4bc22e46b6457cac'
PRESENTATION_ID = 'PLATFORM-F53-DETAIL-CHECK-20261208-v200'
HTML_PATHS = ('index.html', 'topics/f53/index.html')
CHANGED_FILES = set(('site/index.html', 'site/topics/f53/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V199_ADDITIONS = {
    'provenance/platform-presentation.v199.json': ('566897f134ed76ade09c25355733a8d2bea2cbbe792e68d03318297622d9a635', 4462),
    'scripts/home_memorial_intro_publication.py': ('71c70a412b5f7db90d6db9de07b8e1905680e771afe2f76775d65250aad0905b', 729),
}
