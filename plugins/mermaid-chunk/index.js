/**
 * Keeps Mermaid (and its own dependencies) out of the shared "common" JS chunk.
 *
 * Docusaurus's default splitChunks puts Mermaid into common.js, so every page
 * downloads the whole diagram library even when it has no diagrams.
 * With this exclusion Mermaid stays in its own lazy chunk, loaded only when a
 * page actually renders a Mermaid diagram.
 */
module.exports = function mermaidChunkPlugin() {
  return {
    name: 'learneasy-mermaid-chunk',
    configureWebpack(config, isServer) {
      if (isServer) return;
      const cacheGroups = config?.optimization?.splitChunks?.cacheGroups;
      if (cacheGroups?.common) {
        cacheGroups.common.test =
          /[\\/]node_modules[\\/](?!mermaid[\\/]|@mermaid-js[\\/]|dagre[\\/]|d3-[^\\/]+[\\/]|d3[\\/]|elkjs[\\/]|cytoscape[\\/]|khroma[\\/]|@braintree[\\/])/;
      }
    },
  };
};
