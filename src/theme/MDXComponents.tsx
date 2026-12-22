import React from 'react';
import MDXComponents from '@theme-original/MDXComponents';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';
import YouTube from '@site/src/components/YouTube';
import DemoBanner from '@site/src/components/DemoBanner';

/**
 * Components that every .mdx topic can use by name, without an import:
 *   <Tabs>, <TabItem>, <YouTube id="..." title="..." />, <DemoBanner />
 */
export default {
  ...MDXComponents,
  Tabs,
  TabItem,
  YouTube,
  DemoBanner,
};
