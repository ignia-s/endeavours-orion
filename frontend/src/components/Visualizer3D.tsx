import { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';

export const MeteorGlobe = () => {
    const earthRef = useRef<THREE.Mesh>(null);

    // Custom atmosphere shader or simple glow
    return (
        <group>
            {/* Real Earth Mock */}
            <mesh ref={earthRef}>
                <sphereGeometry args={[5, 64, 64]} />
                <meshStandardMaterial
                    color="#05051a"
                    emissive="#000033"
                    roughness={0.7}
                    metalness={0.3}
                />
            </mesh>

            {/* Atmosphere Glow */}
            <mesh>
                <sphereGeometry args={[5.2, 64, 64]} />
                <meshBasicMaterial
                    color="#4a90e2"
                    transparent
                    opacity={0.1}
                    side={THREE.BackSide}
                />
            </mesh>
        </group>
    );
};

export const TrajectoryPath = ({ points }: { points: THREE.Vector3[] }) => {
    const curve = useMemo(() => new THREE.CatmullRomCurve3(points), [points]);

    return (
        <mesh>
            <tubeGeometry args={[curve, 64, 0.05, 8, false]} />
            <meshBasicMaterial color="#ff007f" />
        </mesh>
    );
};
