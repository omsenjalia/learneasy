import React from 'react';
import MDXComponents from '@theme-original/MDXComponents';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';
import YouTube from '@site/src/components/YouTube';
import DemoBanner from '@site/src/components/DemoBanner';
import Graph from '@site/src/components/Graph';
import Projections from '@site/src/components/Projections';
import CurveAnim from '@site/src/components/CurveAnim';
import LiveCode from '@site/src/components/LiveCode';
import Model3D from '@site/src/components/Model3D';
import Circuit from '@site/src/components/Circuit';

/**
 * Components that every .mdx topic can use by name, without an import:
 *   <Tabs>, <TabItem>, <YouTube id="..." title="..." />, <DemoBanner />
 * Study components: <Graph />, <Projections />, <CurveAnim />,
 *   <LiveCode />, <Model3D />, <Circuit />
 */
export default {
  ...MDXComponents,
  Tabs,
  TabItem,
  YouTube,
  DemoBanner,
  Graph,
  Projections,
  CurveAnim,
  LiveCode,
  Model3D,
  Circuit,
};
