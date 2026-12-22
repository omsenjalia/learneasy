// Self-hosted fonts. No Google CDN requests.
// Latin fonts and KaTeX styles load on every page.
// Devanagari and Gujarati @font-face rules are included in the stylesheet, but the browser
// only downloads a font file when the page actually contains characters from that script.
// So Hindi/Gujarati font files are still fetched only on Hindi/Gujarati pages.

import '@fontsource/google-sans-flex/latin-400.css';
import '@fontsource/google-sans-flex/latin-500.css';
import '@fontsource/google-sans-flex/latin-600.css';
import '@fontsource/google-sans-flex/latin-700.css';
import '@fontsource/jetbrains-mono/latin-400.css';
import '@fontsource/jetbrains-mono/latin-600.css';
import '@fontsource/noto-sans-devanagari/devanagari-400.css';
import '@fontsource/noto-sans-devanagari/devanagari-600.css';
import '@fontsource/noto-sans-gujarati/gujarati-400.css';
import '@fontsource/noto-sans-gujarati/gujarati-600.css';
import 'katex/dist/katex.min.css';
