"""Per-state configuration. Instantiated repos edit only this file
(and README title). Everything else is the shared template engine."""

STATE = {
    "slug": "kerala",
    "name": "Kerala Gazette",
    "local_name": "കേരള ഗസറ്റ്",
    "repo": "DigitalIndiaArchiver/KLGazette",
    "portal_url": "https://compose.kerala.gov.in/",
    "languages": "English, Malayalam",
    # Internet Archive identifier prefixes (collection: gazetteofindia).
    # Series follow Public Resource's daily archival patterns; see STATES.md.
    "prefixes": ["in.gazette.kerala_new.", "in.gazette.keralacompose."],
}
