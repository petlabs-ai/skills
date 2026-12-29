import type {CSSProperties} from 'react';
import {ThreeCanvas} from '@remotion/three';
import {
  AbsoluteFill,
  Composition,
  Easing,
  interpolate,
  registerRoot,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {Path, Shape} from 'three';

const AMBER = '#ffb86b';
const TEAL = '#67decd';
const INK = '#f4efe4';
const MUTED = '#aebdd0';
const TWO_PI = Math.PI * 2;
const WIDTH = 1920;
const HEIGHT = 1080;
const STAGE_WIDTH = 1218;
const STAGE_HEIGHT = 688;

const buildGear = (teeth: number, pitchRadius: number) => {
  const shape = new Shape();
  const toothPitch = TWO_PI / teeth;

  for (let tooth = 0; tooth < teeth; tooth++) {
    const profile = [
      [-0.36, pitchRadius - 0.1],
      [-0.17, pitchRadius + 0.08],
      [0.17, pitchRadius + 0.08],
      [0.36, pitchRadius - 0.1],
    ];

    for (const [offset, radius] of profile) {
      const angle = (tooth + offset) * toothPitch;
      const x = Math.cos(angle) * radius;
      const y = Math.sin(angle) * radius;
      if (tooth === 0 && offset === -0.36) {
        shape.moveTo(x, y);
      } else {
        shape.lineTo(x, y);
      }
    }
  }

  shape.closePath();
  const bore = new Path();
  bore.absarc(0, 0, pitchRadius * 0.20, 0, TWO_PI, true);
  shape.holes.push(bore);
  return shape;
};

const DRIVER = {teeth: 12, radius: 0.78, x: -1.56, color: AMBER};
const DRIVEN = {teeth: 24, radius: 1.56, x: 0.78, color: TEAL};
const driverShape = buildGear(DRIVER.teeth, DRIVER.radius);
const drivenShape = buildGear(DRIVEN.teeth, DRIVEN.radius);
const depth = {depth: 0.22, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.015, bevelSegments: 2};

type GearProps = {
  gear: typeof DRIVER;
  shape: Shape;
  angle: number;
  toothPhase?: number;
};

const Gear = ({gear, shape, angle, toothPhase = 0}: GearProps) => (
  <group position={[gear.x, 0, 0]} rotation={[0, 0, angle]}>
    <mesh rotation={[0, 0, toothPhase]}>
      <extrudeGeometry args={[shape, depth]} />
      <meshStandardMaterial color={gear.color} metalness={0.14} roughness={0.42} />
    </mesh>
    <mesh position={[0, 0, 0.238]}>
      <torusGeometry args={[gear.radius * 0.72, 0.012, 8, 64]} />
      <meshBasicMaterial color="#102237" transparent opacity={0.52} />
    </mesh>
    <mesh position={[0, gear.radius * 0.50, 0.255]}>
      <circleGeometry args={[0.065, 32]} />
      <meshBasicMaterial color="#102237" />
    </mesh>
  </group>
);

const GearMotion = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const turns = interpolate(frame, [0.7 * fps, 6.2 * fps], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.bezier(0.42, 0, 0.58, 1),
  });
  const driverAngle = TWO_PI * turns;
  const drivenAngle = -driverAngle * DRIVER.teeth / DRIVEN.teeth;

  return (
    <group position={[0, 0.10, 0]} rotation={[0.24, -0.14, 0]}>
      <Gear gear={DRIVER} shape={driverShape} angle={driverAngle} />
      <Gear gear={DRIVEN} shape={drivenShape} angle={drivenAngle} toothPhase={Math.PI / DRIVEN.teeth} />
    </group>
  );
};

const labelStyle: CSSProperties = {fontSize: 24, fontWeight: 700, letterSpacing: 2.4};

const RotationLabel = ({color, label, value}: {color: string; label: string; value: string}) => (
  <div style={{borderTop: `2px solid ${color}`, padding: '22px 0 34px'}}>
    <div style={{...labelStyle, color}}>{label}</div>
    <div style={{fontSize: 76, fontWeight: 750, letterSpacing: -3, marginTop: 6}}>{value}</div>
  </div>
);

const GearRatio = () => (
  <AbsoluteFill style={{backgroundColor: '#0b1425', color: INK, fontFamily: 'Inter, Segoe UI, Arial, sans-serif'}}>
    <div style={{position: 'absolute', left: 96, top: 88}}>
      <div style={{...labelStyle, color: MUTED}}>GEAR RATIOS</div>
      <div style={{fontSize: 78, fontWeight: 750, letterSpacing: -3, marginTop: 10}}>
        Why the bigger gear turns slower
      </div>
    </div>
    <div style={{position: 'absolute', top: 346, left: 96, width: 433}}>
      <RotationLabel color={AMBER} label="DRIVER · 12 TEETH" value="1 turn" />
      <RotationLabel color={TEAL} label="DRIVEN · 24 TEETH" value="½ turn" />
      <div style={{color: MUTED, fontSize: 29, marginTop: 16}}>Double the teeth, half the speed.</div>
    </div>
    <div style={{
      position: 'absolute', left: 604, top: 265, width: STAGE_WIDTH, height: STAGE_HEIGHT,
      borderRadius: 24, overflow: 'hidden', boxShadow: 'inset 0 0 0 1px #304057',
      backgroundColor: '#111f33',
      backgroundImage: 'radial-gradient(ellipse, #1e304522, #0b142580), linear-gradient(#8297b219 1px, transparent 1px), linear-gradient(90deg, #8297b219 1px, transparent 1px)',
      backgroundSize: '100% 100%, 40px 40px, 40px 40px',
    }}>
      <ThreeCanvas
        width={STAGE_WIDTH}
        height={STAGE_HEIGHT}
        orthographic
        camera={{position: [0, 0, 8], zoom: 181, near: 0.1, far: 30}}
      >
        <ambientLight intensity={1.0} />
        <directionalLight position={[-3, 4, 5]} intensity={2.2} />
        <directionalLight position={[3, -4, 2]} intensity={0.45} color="#bfdcff" />
        <GearMotion />
      </ThreeCanvas>
      <div style={{position: 'absolute', bottom: 22, width: '100%', textAlign: 'center', fontSize: 25, color: MUTED}}>
        Meshed external gears spin in opposite directions.
      </div>
    </div>
  </AbsoluteFill>
);

const Root = () => (
  <Composition id="GearRatio" component={GearRatio} width={WIDTH} height={HEIGHT} fps={30} durationInFrames={240} />
);

registerRoot(Root);
