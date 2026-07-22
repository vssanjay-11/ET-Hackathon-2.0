import { useEffect, useRef, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import * as THREE from 'three';
import { fetchDigitalTwin } from '../services/api';
import { useData } from '../context/DataContext';
import {
  Map, Users, Radio, Wrench, ShieldAlert, Sparkles, Flame, Eye,
  Activity, X, AlertTriangle, CheckCircle, Clock, ThermometerSun, Zap, Shield, Filter, Maximize2, Layers, Cpu
} from 'lucide-react';

const ZONE_METADATA = {
  'Zone-A': { name: 'Blast Furnace #1', color: '#FF1744', type: 'Pyrometallurgy' },
  'Zone-B': { name: 'Rotary Kiln Facility', color: '#FFAB00', type: 'Thermal Processing' },
  'Zone-C': { name: 'Boiler & Steam Power', color: '#FF9100', type: 'High Pressure' },
  'Zone-D': { name: 'Substation & Cooling', color: '#00E5FF', type: 'HVAC & Grid' },
  'Zone-E': { name: 'Chemical Reactor R1', color: '#FF1744', type: 'Hazmat Reaction' },
  'Zone-F': { name: 'Fabrication & Assembly', color: '#2979FF', type: 'Heavy Mfg' },
  'Zone-G': { name: 'Control Room Lab', color: '#00E676', type: 'Command & Control' },
};

export default function DigitalTwin() {
  const mountRef = useRef(null);
  const [twinData, setTwinData] = useState(null);
  const [activeSystemView, setActiveSystemView] = useState('Main3DView'); // Main3DView, HVAC, FireGas, Electrical, Reactor
  const [inspectedObject, setInspectedObject] = useState(null); // Clicked 3D asset modal
  const [showPipes, setShowPipes] = useState(true);
  const [showWorkers, setShowWorkers] = useState(true);
  const [showSensors, setShowSensors] = useState(true);
  const [showEquipment, setShowEquipment] = useState(true);
  const { kpis, sensors } = useData();

  // Fetch initial telemetry
  useEffect(() => {
    fetchDigitalTwin().then(setTwinData).catch(console.error);
    const interval = setInterval(() => fetchDigitalTwin().then(setTwinData).catch(console.error), 3000);
    return () => clearInterval(interval);
  }, []);

  // 3D WebGL Scene Setup using Three.js
  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    const width = container.clientWidth || 800;
    const height = container.clientHeight || 500;

    // 1. Scene & Camera
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x060B18);
    scene.fog = new THREE.FogExp2(0x060B18, 0.012);

    const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 1000);
    camera.position.set(38, 32, 48);
    camera.lookAt(0, 0, 0);

    // 2. Renderer
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;

    // Clear previous canvas
    while (container.firstChild) {
      container.removeChild(container.firstChild);
    }
    container.appendChild(renderer.domElement);

    // 3. Lighting System
    const ambientLight = new THREE.AmbientLight(0x1a2942, 1.8);
    scene.add(ambientLight);

    const dirLight = new THREE.DirectionalLight(0x00e5ff, 1.5);
    dirLight.position.set(25, 40, 20);
    dirLight.castShadow = true;
    scene.add(dirLight);

    const furnacePointLight = new THREE.PointLight(0xff1744, 3, 25);
    furnacePointLight.position.set(-18, 6, -12);
    scene.add(furnacePointLight);

    const reactorPointLight = new THREE.PointLight(0x00e5ff, 2.5, 25);
    reactorPointLight.position.set(16, 6, 14);
    scene.add(reactorPointLight);

    // 4. Ground Grid Platform
    const gridHelper = new THREE.GridHelper(70, 35, 0x00e5ff, 0x121e36);
    gridHelper.position.y = 0;
    scene.add(gridHelper);

    const floorGeo = new THREE.PlaneGeometry(70, 70);
    const floorMat = new THREE.MeshStandardMaterial({
      color: 0x0a0f24,
      roughness: 0.8,
      metalness: 0.5,
    });
    const floorMesh = new THREE.Mesh(floorGeo, floorMat);
    floorMesh.rotation.x = -Math.PI / 2;
    floorMesh.position.y = -0.1;
    floorMesh.receiveShadow = true;
    scene.add(floorMesh);

    // Group for interactable 3D objects
    const objectsGroup = new THREE.Group();
    scene.add(objectsGroup);

    // 5. 3D Industrial Machinery Assets Creation
    const create3DFacility = () => {
      // Zone A — Blast Furnace #1 (Tall Cylinder with glowing molten core)
      const furnaceGeo = new THREE.CylinderGeometry(4.5, 5.5, 12, 24);
      const furnaceMat = new THREE.MeshStandardMaterial({ color: 0x2a1420, metalness: 0.8, roughness: 0.3 });
      const furnace = new THREE.Mesh(furnaceGeo, furnaceMat);
      furnace.position.set(-18, 6, -12);
      furnace.castShadow = true;
      furnace.userData = { id: 'EQ-BLAST-01', name: 'Blast Furnace #1', zone: 'Zone-A', health: 88.5, type: 'Furnace' };
      objectsGroup.add(furnace);

      const furnaceTop = new THREE.Mesh(
        new THREE.ConeGeometry(4.5, 4, 24),
        new THREE.MeshStandardMaterial({ color: 0xff1744, emissive: 0xff1744, emissiveIntensity: 0.4 })
      );
      furnaceTop.position.set(-18, 14, -12);
      objectsGroup.add(furnaceTop);

      // Zone E — Chemical Reactor Unit R1 (Spherical Tank + Agitator Motor)
      const reactorGeo = new THREE.SphereGeometry(4, 24, 24);
      const reactorMat = new THREE.MeshStandardMaterial({ color: 0x12243d, metalness: 0.9, roughness: 0.2 });
      const reactor = new THREE.Mesh(reactorGeo, reactorMat);
      reactor.position.set(16, 5, 14);
      reactor.castShadow = true;
      reactor.userData = { id: 'EQ-CHEM-01', name: 'Chemical Reactor Unit R1', zone: 'Zone-E', health: 74.2, type: 'Hazmat Vessel' };
      objectsGroup.add(reactor);

      // Zone C — Boiler Unit (Rectangular Industrial Boiler)
      const boilerGeo = new THREE.BoxGeometry(8, 7, 10);
      const boilerMat = new THREE.MeshStandardMaterial({ color: 0x1c2b4a, metalness: 0.7, roughness: 0.4 });
      const boiler = new THREE.Mesh(boilerGeo, boilerMat);
      boiler.position.set(-15, 3.5, 14);
      boiler.castShadow = true;
      boiler.userData = { id: 'EQ-[#FF9100]-01', name: 'High-Pressure Steam Boiler', zone: 'Zone-C', health: 91.0, type: 'Boiler' };
      objectsGroup.add(boiler);

      // Zone D — Electrical Substation & Cooling Cylinders
      const subGeo = new THREE.BoxGeometry(7, 5, 7);
      const subMat = new THREE.MeshStandardMaterial({ color: 0x0e3047, metalness: 0.6, roughness: 0.3 });
      const substation = new THREE.Mesh(subGeo, subMat);
      substation.position.set(18, 2.5, -14);
      substation.castShadow = true;
      substation.userData = { id: 'EQ-ELEC-01', name: 'Main Electrical Transformer T1', zone: 'Zone-D', health: 96.4, type: 'Grid Substation' };
      objectsGroup.add(substation);

      // 6. 3D Industrial Pipelines Network (Glowing Red Reactant + Cyan Coolant Lines)
      const createPipelines = () => {
        // Cold Water Pipe Line (Cyan)
        const pipePath1 = new THREE.CatmullRomCurve3([
          new THREE.Vector3(-18, 8, -12),
          new THREE.Vector3(-5, 10, -5),
          new THREE.Vector3(16, 7, 14),
        ]);
        const pipeGeo1 = new THREE.TubeGeometry(pipePath1, 32, 0.6, 12, false);
        const pipeMat1 = new THREE.MeshStandardMaterial({ color: 0x00e5ff, emissive: 0x00e5ff, emissiveIntensity: 0.6, metalness: 0.8 });
        const pipeMesh1 = new THREE.Mesh(pipeGeo1, pipeMat1);
        pipeMesh1.userData = { id: 'PIPE-COOLANT-01', name: 'Main Chilled Water Loop', type: 'Coolant Pipeline', flowRate: '450 L/min' };
        objectsGroup.add(pipeMesh1);

        // Hot Steam Line (Red)
        const pipePath2 = new THREE.CatmullRomCurve3([
          new THREE.Vector3(-15, 6, 14),
          new THREE.Vector3(0, 11, 0),
          new THREE.Vector3(18, 5, -14),
        ]);
        const pipeGeo2 = new THREE.TubeGeometry(pipePath2, 32, 0.6, 12, false);
        const pipeMat2 = new THREE.MeshStandardMaterial({ color: 0xff1744, emissive: 0xff1744, emissiveIntensity: 0.6, metalness: 0.8 });
        const pipeMesh2 = new THREE.Mesh(pipeGeo2, pipeMat2);
        pipeMesh2.userData = { id: 'PIPE-STEAM-01', name: 'High Pressure Steam Circuit', type: 'Steam Line', temp: '280°C' };
        objectsGroup.add(pipeMesh2);
      };
      createPipelines();

      // 7. 3D Worker Avatars
      const workerPositions = [
        { x: -14, z: -8, name: 'Suresh Patel (RFID)', id: 'W-101', zone: 'Zone-A' },
        { x: 12, z: 10, name: 'Ramesh Kumar (RFID)', id: 'W-102', zone: 'Zone-E' },
        { x: -10, z: 12, name: 'Priya Sharma (RFID)', id: 'W-103', zone: 'Zone-C' },
        { x: 14, z: -10, name: 'Vikram Singh (RFID)', id: 'W-104', zone: 'Zone-D' },
      ];

      workerPositions.forEach((wp) => {
        const wGroup = new THREE.Group();
        wGroup.position.set(wp.x, 1.2, wp.z);

        const capGeo = new THREE.CapsuleGeometry(0.6, 1.2, 8, 16);
        const capMat = new THREE.MeshStandardMaterial({ color: 0x00e676, emissive: 0x00e676, emissiveIntensity: 0.3 });
        const capMesh = new THREE.Mesh(capGeo, capMat);
        capGroupMesh(wGroup, capMesh);

        // Ring aura
        const ringGeo = new THREE.RingGeometry(0.8, 1.2, 16);
        const ringMat = new THREE.MeshBasicMaterial({ color: 0x00e676, side: THREE.DoubleSide });
        const ring = new THREE.Mesh(ringGeo, ringMat);
        ring.rotation.x = Math.PI / 2;
        ring.position.y = -0.9;
        wGroup.add(ring);

        wGroup.userData = { id: wp.id, name: wp.name, zone: wp.zone, ppe: 'Compliant', type: 'Worker' };
        objectsGroup.add(wGroup);
      });

      function capGroupMesh(grp, msh) {
        grp.add(msh);
      }
    };

    create3DFacility();

    // 8. Mouse Interaction (Raycasting)
    const raycaster = new THREE.Raycaster();
    const mouse = new THREE.Vector2();

    const onPointerDown = (event) => {
      const rect = renderer.domElement.getBoundingClientRect();
      mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
      mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;

      raycaster.setFromCamera(mouse, camera);
      const intersects = raycaster.intersectObjects(objectsGroup.children, true);

      if (intersects.length > 0) {
        let obj = intersects[0].object;
        while (obj && !obj.userData?.id && obj.parent !== objectsGroup) {
          obj = obj.parent;
        }
        if (obj && obj.userData?.id) {
          setInspectedObject(obj.userData);
        }
      }
    };

    renderer.domElement.addEventListener('pointerdown', onPointerDown);

    // 9. Animation Loop
    let reqId;
    const animate = () => {
      reqId = requestAnimationFrame(animate);

      // Rotate camera gently
      const time = Date.now() * 0.0003;
      camera.position.x = 42 * Math.cos(time);
      camera.position.z = 42 * Math.sin(time);
      camera.lookAt(0, 2, 0);

      renderer.render(scene, camera);
    };

    animate();

    // Handle Window Resize
    const handleResize = () => {
      if (!container) return;
      const w = container.clientWidth;
      const h = container.clientHeight;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };

    window.addEventListener('resize', handleResize);

    return () => {
      cancelAnimationFrame(reqId);
      window.removeEventListener('resize', handleResize);
      renderer.domElement.removeEventListener('pointerdown', onPointerDown);
      renderer.dispose();
    };
  }, []);

  return (
    <div className="space-y-6 select-none pb-8">
      {/* Header Banner */}
      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4 card-panel p-6 border-l-4 border-l-[#00E5FF]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(0,229,255,0.12)] text-[#00E5FF] text-[10px] font-extrabold tracking-widest uppercase border border-[rgba(0,229,255,0.3)]">
              INTERACTIVE 3D WEBGL ENGINE
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <Map className="text-[#00E5FF]" /> Industrial 3D Digital Twin Command
          </h1>
        </div>

        {/* System View Selector Bar (Inspired by 51World & Autodesk Reference Images 2 & 3) */}
        <div className="flex items-center gap-2 overflow-x-auto custom-scrollbar">
          {['Main3DView', 'HVAC & Piping', 'Fire & Gas', 'Electrical Grid', 'Chemical Reactor'].map((sys) => {
            const isAct = activeSystemView === sys;
            return (
              <button
                key={sys}
                onClick={() => setActiveSystemView(sys)}
                className={`px-3.5 py-2 rounded-xl text-xs font-bold whitespace-nowrap transition-all cursor-pointer ${
                  isAct
                    ? 'bg-[#2979FF] text-white shadow-lg shadow-[rgba(41,121,255,0.35)]'
                    : 'bg-[#121B36] text-[#94A3B8] border border-[rgba(41,121,255,0.2)] hover:text-white'
                }`}
              >
                {sys}
              </button>
            );
          })}
        </div>
      </div>

      {/* Main 3D Viewport + HUD Panels Layout (3D Center Viewport surrounded by HUD Overlays like Reference Image 2 & 3) */}
      <div className="relative rounded-3xl overflow-hidden card-panel border border-[rgba(0,229,255,0.25)] shadow-2xl h-[34rem]">
        {/* Three.js 3D WebGL Canvas Viewport Container */}
        <div ref={mountRef} className="w-full h-full cursor-grab active:cursor-grabbing" />

        {/* Top-Left Telemetry HUD Overlay (Reference Image 2 & 3) */}
        <div className="absolute top-5 left-5 z-20 pointer-events-none space-y-3 hidden sm:block">
          <div className="p-3.5 rounded-2xl bg-[#070B1A]/85 backdrop-blur-xl border border-[rgba(0,229,255,0.25)] shadow-xl w-60">
            <span className="text-[10px] font-extrabold text-[#00E5FF] uppercase tracking-wider block mb-1">
              Compressed Gas Supply
            </span>
            <div className="flex items-baseline gap-2">
              <span className="text-xl font-extrabold text-white font-mono">1,002.15</span>
              <span className="text-xs text-[#94A3B8] font-bold">kPa</span>
            </div>
            <div className="w-full bg-[#121B36] h-1.5 rounded-full mt-2 overflow-hidden">
              <div className="bg-[#00E5FF] h-full w-[78%]" />
            </div>
          </div>

          <div className="p-3.5 rounded-2xl bg-[#070B1A]/85 backdrop-blur-xl border border-[rgba(0,230,118,0.25)] shadow-xl w-60">
            <span className="text-[10px] font-extrabold text-[#00E676] uppercase tracking-wider block mb-1">
              Active Air Flow Efficiency
            </span>
            <div className="flex items-baseline gap-2">
              <span className="text-xl font-extrabold text-white font-mono">94.8%</span>
              <span className="text-xs text-[#00E676] font-bold">Optimal</span>
            </div>
          </div>
        </div>

        {/* Top-Right Telemetry HUD Overlay (Reference Image 2 & 3) */}
        <div className="absolute top-5 right-5 z-20 pointer-events-none space-y-3 hidden sm:block">
          <div className="p-3.5 rounded-2xl bg-[#070B1A]/85 backdrop-blur-xl border border-[rgba(255,171,0,0.25)] shadow-xl w-64">
            <span className="text-[10px] font-extrabold text-[#FFAB00] uppercase tracking-wider block mb-1">
              Machinery Health Index
            </span>
            <div className="space-y-1.5">
              <div className="flex justify-between text-xs font-bold text-white">
                <span>Furnace #1</span>
                <span className="text-[#00E676] font-mono">88.5%</span>
              </div>
              <div className="flex justify-between text-xs font-bold text-white">
                <span>Reactor Unit R1</span>
                <span className="text-[#FFAB00] font-mono">74.2%</span>
              </div>
              <div className="flex justify-between text-xs font-bold text-white">
                <span>Boiler System</span>
                <span className="text-[#00E676] font-mono">91.0%</span>
              </div>
            </div>
          </div>
        </div>

        {/* Bottom Orbit Guidance Overlay */}
        <div className="absolute bottom-4 left-6 z-20 pointer-events-none text-xs font-bold text-[#94A3B8] bg-[#070B1A]/80 px-3 py-1.5 rounded-xl border border-[rgba(255,255,255,0.08)] flex items-center gap-2">
          <Sparkles size={14} className="text-[#00E5FF]" />
          <span>360° Mouse Orbit Perspective Active • Click ANY 3D Asset for Telemetry</span>
        </div>
      </div>

      {/* 3D ASSET TELEMETRY INSPECTION MODAL (When any 3D Machine/Pipe/Worker is Clicked) */}
      <AnimatePresence>
        {inspectedObject && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md"
          >
            <motion.div
              initial={{ scale: 0.85, y: 20 }}
              animate={{ scale: 1, y: 0 }}
              exit={{ scale: 0.85, y: 20 }}
              className="w-full max-w-md bg-[#121B36] p-6 rounded-2xl border-2 border-[#00E5FF] shadow-2xl relative"
            >
              <button
                onClick={() => setInspectedObject(null)}
                className="absolute top-4 right-4 text-[#94A3B8] hover:text-white transition-colors cursor-pointer"
              >
                <X size={20} />
              </button>

              <div className="flex items-center gap-3 pb-3 border-b border-[rgba(255,255,255,0.08)] mb-4">
                <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-[#00E5FF] to-[#2979FF] flex items-center justify-center text-xl text-[#070B1A] font-extrabold shadow-lg">
                  ⚙️
                </div>
                <div>
                  <span className="text-[10px] font-extrabold text-[#00E5FF] uppercase tracking-wider font-mono">
                    3D Digital Twin Telemetry Node
                  </span>
                  <h3 className="text-lg font-extrabold text-white">{inspectedObject.name}</h3>
                  <p className="text-xs text-[#94A3B8]">ID: {inspectedObject.id} • Type: {inspectedObject.type || 'Machinery'}</p>
                </div>
              </div>

              <div className="space-y-3 mb-6">
                <div className="p-3.5 rounded-xl bg-[#0A0F24] border border-[rgba(41,121,255,0.2)] flex justify-between items-center">
                  <span className="text-xs font-bold text-[#94A3B8]">Zone Location</span>
                  <span className="text-xs font-extrabold text-white font-mono">{inspectedObject.zone || 'Zone-A'}</span>
                </div>

                {inspectedObject.health && (
                  <div className="p-3.5 rounded-xl bg-[#0A0F24] border border-[rgba(0,230,118,0.2)] flex justify-between items-center">
                    <span className="text-xs font-bold text-[#94A3B8]">Health Index</span>
                    <span className="text-sm font-extrabold text-[#00E676] font-mono">{inspectedObject.health}%</span>
                  </div>
                )}
              </div>

              <button
                onClick={() => setInspectedObject(null)}
                className="w-full py-3 rounded-xl bg-[#00E5FF] text-[#070B1A] font-extrabold text-xs uppercase tracking-wider shadow-lg hover:bg-[#00B0FF] transition-colors cursor-pointer"
              >
                Close Telemetry Inspection
              </button>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
