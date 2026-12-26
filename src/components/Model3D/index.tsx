import React, {useEffect, useRef, useState} from 'react';
import type * as THREE_NS from 'three';
import {useLabels, type LabelSet} from '../common/labels';
import LazyMount from '../common/LazyMount';
import styles from './styles.module.css';

type Labels = {
  loading: string;
  viewer: string;
  noModel: string;
  real: string;
  example: string;
  failed: string;
  loadFailed: string;
};

const LABELS: LabelSet<Labels> = {
  en: {
    loading: 'Loading 3D model…',
    viewer: '3D model. Drag to turn, pinch or scroll to zoom.',
    noModel: 'No 3D model file was given, so an example shape is shown.',
    real: 'Model',
    example: 'Example shape',
    failed: 'The 3D view could not start on this device. The description above still works.',
    loadFailed: 'The model file could not be loaded, so an example shape is shown instead.',
  },
  hi: {
    loading: '3D मॉडल लोड हो रहा है…',
    viewer: '3D मॉडल। घुमाने के लिए खींचें, ज़ूम के लिए पिंच या स्क्रॉल करें।',
    noModel: 'कोई 3D मॉडल फ़ाइल नहीं दी गई, इसलिए एक उदाहरण आकृति दिखाई जा रही है।',
    real: 'मॉडल',
    example: 'उदाहरण आकृति',
    failed: 'इस डिवाइस पर 3D दृश्य शुरू नहीं हो सका। ऊपर का विवरण फिर भी काम करता है।',
    loadFailed: 'मॉडल फ़ाइल लोड नहीं हो सकी, इसलिए उदाहरण आकृति दिखाई जा रही है।',
  },
  gu: {
    loading: '3D મોડલ લોડ થઈ રહ્યું છે…',
    viewer: '3D મોડલ. ફેરવવા માટે ખેંચો, ઝૂમ માટે પિંચ અથવા સ્ક્રોલ કરો.',
    noModel: 'કોઈ 3D મોડલ ફાઇલ આપવામાં આવી નથી, તેથી ઉદાહરણ આકાર બતાવાય છે.',
    real: 'મોડલ',
    example: 'ઉદાહરણ આકાર',
    failed: 'આ ઉપકરણ પર 3D દૃશ્ય શરૂ થઈ શક્યું નહીં. ઉપરનું વર્ણન હજી પણ કામ કરે છે.',
    loadFailed: 'મોડલ ફાઇલ લોડ થઈ શકી નહીં, તેથી ઉદાહરણ આકાર બતાવાય છે.',
  },
};

type Props = {
  /** Path to a .glb or .gltf model in /static, e.g. "/models/part.glb". */
  src?: string;
  /** Still image shown until the 3D viewer loads. */
  poster?: string;
  /** Alt text for the model. Used as the accessible name. */
  alt: string;
  /** Viewer height in pixels. Default 360. */
  height?: number;
};

/** three.js is a large library, so it is loaded on demand: only on pages that
 *  actually show a 3D model, when this component mounts. */
async function loadThree() {
  const THREE = await import('three');
  const {OrbitControls} = await import('three/examples/jsm/controls/OrbitControls.js');
  const {GLTFLoader} = await import('three/examples/jsm/loaders/GLTFLoader.js');
  return {THREE, OrbitControls, GLTFLoader};
}

export default function Model3D({src, poster, alt, height = 360}: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  return (
    <figure className={styles.model}>
      {poster && (
        <img className={styles.poster} src={poster} alt={alt} width="480" height="320" loading="lazy" />
      )}
      {/* three.js is heavy: it downloads only when the viewer scrolls into view. */}
      <LazyMount height={height} label={labels.loading}>
        <OnScreen height={height}>
          <Viewer src={src} alt={alt} height={height} />
        </OnScreen>
      </LazyMount>
      {!src && <figcaption className={styles.note}>{labels.noModel}</figcaption>}
    </figure>
  );
}

/** Phones allow only a few WebGL views at once, so off-screen viewers are removed. */
function OnScreen({height, children}: {height: number; children: React.ReactNode}): React.JSX.Element {
  const ref = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(false);
  useEffect(() => {
    const observer = new IntersectionObserver(([entry]) => setVisible(entry.isIntersecting), {
      rootMargin: '150px',
    });
    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, []);
  return (
    <div ref={ref} style={{minHeight: height}}>
      {visible && children}
    </div>
  );
}

type ThreeObject = THREE_NS.Object3D;

function Viewer({src, alt, height}: {src?: string; alt: string; height: number}): React.JSX.Element {
  const labels = useLabels(LABELS);
  const hostRef = useRef<HTMLDivElement>(null);
  const [state, setState] = useState<'loading' | 'ready' | 'failed'>('loading');
  const [usedExample, setUsedExample] = useState(!src);
  const [fileMissing, setFileMissing] = useState(false);

  useEffect(() => {
    const host = hostRef.current;
    if (!host) return undefined;
    let disposed = false;
    let cleanup = () => {};

    loadThree()
      .then(({THREE, OrbitControls, GLTFLoader}) => {
        if (disposed) return;
        const width = host.clientWidth || 320;
        const renderer = new THREE.WebGLRenderer({antialias: true, alpha: true});
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        renderer.setSize(width, height);
        host.appendChild(renderer.domElement);

        const scene = new THREE.Scene();
        const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
        // Far enough back that the whole part fits with a margin on a narrow phone.
        camera.position.set(3.2, 2.5, 5);

        scene.add(new THREE.AmbientLight(0xffffff, 1.4));
        const key = new THREE.DirectionalLight(0xffffff, 2.2);
        key.position.set(4, 6, 3);
        scene.add(key);
        const rim = new THREE.DirectionalLight(0xffffff, 0.8);
        rim.position.set(-4, 2, -3);
        scene.add(rim);

        const controls = new OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.enablePan = false;
        controls.minDistance = 1.5;
        controls.maxDistance = 12;

        const material = new THREE.MeshStandardMaterial({
          color: getComputedStyle(document.documentElement).getPropertyValue('--ifm-color-primary').trim() || '#0d6e5c',
          metalness: 0.15,
          roughness: 0.55,
        });

        const fit = (object: ThreeObject) => {
          const box = new THREE.Box3().setFromObject(object);
          const size = box.getSize(new THREE.Vector3());
          const center = box.getCenter(new THREE.Vector3());
          const maxDim = Math.max(size.x, size.y, size.z) || 1;
          const scale = 3 / maxDim;
          object.scale.setScalar(scale);
          // The offset has to be scaled too, or off-centre parts leave the view.
          object.position.copy(center).multiplyScalar(-scale);
          controls.update();
          renderer.render(scene, camera);
        };

        // Built-in example shape: an L-shaped block, the same part used on the
        // EGD "projections" page. Real Fusion 360 files replace it later.
        const showExample = () => {
          const group = new THREE.Group();
          const base = new THREE.Mesh(new THREE.BoxGeometry(3, 1, 2), material);
          base.position.y = 0.5;
          group.add(base);
          const arm = new THREE.Mesh(new THREE.BoxGeometry(1, 3, 1), material);
          arm.position.set(-1, 2, -0.5);
          group.add(arm);
          const edges = new THREE.LineSegments(
            new THREE.EdgesGeometry(new THREE.BoxGeometry(3.01, 1.01, 2.01)),
            new THREE.LineBasicMaterial({color: 0x000000, transparent: true, opacity: 0.25}),
          );
          edges.position.y = 0.5;
          group.add(edges);
          scene.add(group);
          fit(group);
          setUsedExample(true);
          setState('ready');
        };

        if (src) {
          new GLTFLoader().load(
            src,
            (gltf) => {
              if (disposed) return;
              const model = gltf.scene;
              model.traverse((child) => {
                const mesh = child as unknown as {isMesh?: boolean; material?: unknown};
                if (mesh.isMesh) mesh.material = material;
              });
              // Outline sharp edges so flat faces stay readable.
              const meshes: THREE_NS.Mesh[] = [];
              model.traverse((child) => {
                if ((child as THREE_NS.Mesh).isMesh) meshes.push(child as THREE_NS.Mesh);
              });
              meshes.forEach((mesh) => {
                mesh.add(
                  new THREE.LineSegments(
                    new THREE.EdgesGeometry(mesh.geometry, 35),
                    new THREE.LineBasicMaterial({color: 0x000000}),
                  ),
                );
              });
              scene.add(model);
              fit(model);
              setUsedExample(false);
              setState('ready');
            },
            undefined,
            () => {
              if (disposed) return;
              // A missing or broken file should never leave an empty box.
              setFileMissing(true);
              showExample();
            },
          );
        } else {
          showExample();
        }

        let frame = 0;
        const animate = () => {
          frame = requestAnimationFrame(animate);
          controls.update();
          renderer.render(scene, camera);
        };
        renderer.render(scene, camera);
        animate();

        const resize = () => {
          const w = host.clientWidth || width;
          renderer.setSize(w, height);
          camera.aspect = w / height;
          camera.updateProjectionMatrix();
        };
        const observer = new ResizeObserver(resize);
        observer.observe(host);

        cleanup = () => {
          cancelAnimationFrame(frame);
          observer.disconnect();
          controls.dispose();
          renderer.dispose();
          renderer.forceContextLoss();
          renderer.domElement.remove();
        };
      })
      .catch(() => setState('failed'));

    return () => {
      disposed = true;
      cleanup();
    };
  }, [src, height]);

  return (
    <div className={styles.viewer}>
      <div
        ref={hostRef}
        className={styles.host}
        style={{height}}
        role="img"
        aria-label={alt}
      />
      <span className={styles.badge}>{usedExample ? labels.example : labels.real}</span>
      {state === 'loading' && <p className={styles.status}>{labels.loading}</p>}
      {state === 'failed' && <p className={styles.status}>{labels.failed}</p>}
      {fileMissing && <p className={styles.note}>{labels.loadFailed}</p>}
    </div>
  );
}
