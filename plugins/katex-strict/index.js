/**
 * Remark plugin: fail the Docusaurus build when a formula cannot be parsed by KaTeX.
 *
 * rehype-katex (v7) catches KaTeX errors and renders a red error span instead of failing,
 * even with throwOnError: true. This plugin runs earlier (on the remark math nodes produced
 * by remark-math) and throws, so `npm run build` stops with a clear message.
 */
const katex = require('katex');

function katexStrict() {
  return (tree, file) => {
    const fileName = (file && (file.path || (file.history && file.history[0]))) || 'unknown file';

    const visit = (node) => {
      if (!node || typeof node !== 'object') return;

      if (node.type === 'math' || node.type === 'inlineMath') {
        const displayMode = node.type === 'math';
        try {
          katex.renderToString(node.value, {
            displayMode,
            throwOnError: true,
            strict: 'ignore',
          });
        } catch (error) {
          const line =
            node.position && node.position.start ? ` (line ${node.position.start.line})` : '';
          throw new Error(
            `Broken ${displayMode ? 'display' : 'inline'} formula in ${fileName}${line}: ${error.message}`,
          );
        }
      }

      if (Array.isArray(node.children)) {
        for (const child of node.children) visit(child);
      }
    };

    visit(tree);
  };
}

module.exports = katexStrict;
