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
    # Servants of Knowledge HTML/table conversions, keyed by IA identifier
    # (egazette.servantsofknowledge.in/details/<identifier>/). Only series
    # whose identifiers match their slug scheme belong here.
    "html_base_url": "https://egazette.servantsofknowledge.in/details/",
    "html_prefixes": ["in.gazette.kerala_new.", "in.gazette.keralacompose."],
}
