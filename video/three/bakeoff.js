import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RectAreaLightUniformsLib } from "three/addons/lights/RectAreaLightUniformsLib.js";
import { GTAOPass } from "three/addons/postprocessing/GTAOPass.js";
import { FullScreenQuad } from "three/addons/postprocessing/Pass.js";
import { FXAAShader } from "three/addons/shaders/FXAAShader.js";

const input = "../../build/bakeoff3d/export/";
// Chromium allows local XHR with --allow-file-access-from-files, but
// fetch (also used by GLTFLoader.loadAsync) rejects file: URLs.
function local(name, type) {
  return new Promise((resolve, reject) => {
    const request = new XMLHttpRequest();
    request.open("GET", input + name);
    request.responseType = type;
    request.onload = () => request.response ? resolve(request.response) : reject(new Error(name));
    request.onerror = () => reject(new Error("Cannot read " + name));
    request.send();
  });
}
const [{ scene: model }, ...shots] = await Promise.all([
  local("scene.glb", "arraybuffer").then(data => new GLTFLoader().parseAsync(data, input)),
  ...["cold_car", "cold_red"].map(id => local(id + ".json", "json")),
]);
const [width, height] = shots[0].res;
const renderer = new THREE.WebGLRenderer({
  canvas: document.querySelector("canvas"), preserveDrawingBuffer: true, powerPreference: "high-performance",
});
renderer.setSize(width, height);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(shots[0].vfov_deg, width / height, 0.01, 6);
scene.background = new THREE.Color("#1b2740");
scene.add(model);
model.updateMatrixWorld(true);
const car = model.getObjectByName("car");
const target = new THREE.Vector3();

// The GLB has the sun and the LED points. Blender area lights need rebuilding.
// Positions in metres, Blender (x, y, z) becomes glTF (x, z, -y).
const room = new RoomEnvironment();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(room, 0.04).texture;
scene.environmentIntensity = 0.18;
pmrem.dispose();
room.dispose();
RectAreaLightUniformsLib.init();
model.getObjectByName("far_fill").intensity = 0.35;
function panel(color, power, w, h, x, y, z) {
  const light = new THREE.RectAreaLight(color, 1, w, h);
  light.power = power;
  light.position.set(x, y, z);
  light.lookAt(0.03, 0.006, 0);
  scene.add(light);
  return light;
}
panel("#fff3e6", 3, 0.45, 0.27, -0.19, 0.346, 0.26);
panel("#cfe6ff", 4.2, 0.16, 0.096, 0.19, 0.126, -0.30);
panel("#b7c8ff", 0.54, 0.5, 0.30, 0.33, 0.086, 0.16);
panel("#ffffff", 0.9, 0.6, 0.36, 0.03, 0.506, 0);
const lane = panel("#fff3e6", 9, 0.45, 1.1, -0.00761, 0.42, 0.45);
lane.lookAt(0.068, 0, 0.343);

// RectAreaLight has no shadow map. Project a soft visibility mask down
// the lane, covering the entire move with a fixed texel size.
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.VSMShadowMap;
const shadow = new THREE.DirectionalLight(0xffffff, 0);
shadow.position.set(-0.085, 0.65, 0.53);
shadow.target.position.set(0.045, 0, 0.40);
shadow.castShadow = true;
shadow.shadow.mapSize.set(1024, 4096);
shadow.shadow.camera.up.set(0, 0, -1);
Object.assign(shadow.shadow.camera, { left: -0.18, right: 0.18, bottom: -0.75, top: 0.75, near: 0.48, far: 0.86 });
shadow.shadow.camera.updateProjectionMatrix();
Object.assign(shadow.shadow, { radius: 14, blurSamples: 24, bias: -0.001, normalBias: 0.00024 });
renderer.shadowMap.autoUpdate = false;
scene.add(shadow, shadow.target);

// Filter each periodic line analytically across the pixel footprint. The
// grid origin and units are those of the original mesh (local millimetres).
function grid(shader) {
  const colors = shots[0].procedural.gridmat.base_line_major.map(hex => new THREE.Color(hex));
  shader.uniforms.tones = { value: colors };
  shader.vertexShader = "varying vec2 matMM;\n" + shader.vertexShader.replace(
    "#include <begin_vertex>", "#include <begin_vertex>\nmatMM = position.xz;");
  shader.fragmentShader = `
    varying vec2 matMM;
    uniform vec3 tones[3];
    vec2 integral(vec2 x, float duty) {
      return floor(x) * duty + min(fract(x), vec2(duty));
    }
    float gridLine(float pitch, float lineWidth) {
      float duty = lineWidth / pitch;
      vec2 uv = matMM / pitch + 0.5 * duty;
      vec2 span = max(fwidth(uv), vec2(0.00001));
      vec2 cover = (integral(uv + span*0.5, duty) - integral(uv - span*0.5, duty)) / span;
      return 1.0 - (1.0 - cover.x) * (1.0 - cover.y);
    }
  ` + shader.fragmentShader.replace("#include <color_fragment>", `
    diffuseColor.rgb = mix(tones[0], tones[1], 0.6 * gridLine(10.0, 0.25));
    diffuseColor.rgb = mix(diffuseColor.rgb, tones[2], 0.75 * gridLine(50.0, 0.5));
  `);
}

// uk.pcb_material uses object coordinates. The GLB contains the images
// and their KHR_texture_transform but has texCoord -1 and no UV attribute.
const pcb = model.getObjectByName("uno_pcb");
const pos = pcb.geometry.attributes.position;
const uv = new THREE.BufferAttribute(new Float32Array(pos.count * 2), 2);
for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i), 1 + pos.getZ(i));
pcb.geometry.setAttribute("uv", uv);
for (const map of [pcb.material.map, pcb.material.normalMap, pcb.material.metalnessMap]) map.channel = 0;
pcb.material.roughnessMap = null;

const materials = new Set();
model.traverse(obj => {
  if (!obj.isMesh) return;
  obj.castShadow = obj.name !== "gridmat";
  obj.receiveShadow = true;
  materials.add(obj.material);
});
for (const m of materials) {
  if (m.map) m.map.anisotropy = renderer.capabilities.getMaxAnisotropy();
  if (m.name === "bbtop" || m.name === "unopcb_art") {
    // These are height maps, not tangent-space XYZ normals.
    m.bumpMap = m.normalMap;
    m.bumpMap.anisotropy = m.map.anisotropy;
    m.normalMap = null;
    m.bumpScale = m.name === "bbtop" ? 0.32 : 0.08;
  }
  // Compensate for the additional diffuse room light on the painted body
  // and the missing breadboard reflection in the metal leads.
  if (m.name === "car_body") {
    m.color.multiply(new THREE.Color(0.82, 0.58, 0.48));
    m.roughness = 0.43;
  }
  if (m.name === "legsteel" || m.name === "leg") m.metalness = 0.68;
  if (m.name === "car_hub") m.envMapIntensity = 0.11;
  const mat = m.name === "gridmat";
  const lens = /^led_(red|green|yellow)_dome$/.test(m.name);
  m.customProgramCacheKey = () => mat ? "grid" : lens ? "lens" : "studio";
  m.onBeforeCompile = shader => {
    if (mat) grid(shader);
    shader.fragmentShader = shader.fragmentShader
      .replace("#include <shadowmap_pars_fragment>", "#include <shadowmap_pars_fragment>\n#include <shadowmask_pars_fragment>")
      .replace("#include <opaque_fragment>", `
        outgoingLight = mix(totalEmissiveRadiance, outgoingLight, mix(${mat ? "0.23" : "0.6"}, 1.0, getShadowMask()));
        #include <opaque_fragment>
      `);
    // In the HDR buffer alpha above 1 stores coverage of the active
    // emitter. No specular highlight can create a halo.
    if (lens) shader.fragmentShader = shader.fragmentShader.replace("#include <dithering_fragment>",
      "if (length(totalEmissiveRadiance) > 0.0) gl_FragColor.a = 2.0;");
  };
}

const lamps = Object.entries(shots[0].leds).map(([zone, name]) => {
  const group = model.getObjectByName(name);
  const light = group.getObjectByName(name + "_light");
  const dome = group.getObjectByName(name + "_dome").material;
  dome.emissive.copy(light.color);
  dome.side = THREE.FrontSide;
  light.distance = 0.026;
  light.decay = 1; // keep the tiny source finite at the surface of the lens
  return { zone, light, dome };
});

// Supersample shading at 2x on each axis. The first mip is a 2x2 box
// resolve. Higher mips prefilter large circles of confusion and LED bloom.
const hdr = new THREE.WebGLRenderTarget(width * 2, height * 2, {
  type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter,
});
const ao = new GTAOPass(scene, camera, width, height, undefined,
  { radius: 0.011, thickness: 0.014, distanceExponent: 1.6, samples: 30 },
  { depthPhi: 0.0015, radius: 5, samples: 16 });
ao.output = GTAOPass.OUTPUT.Off; // use its denoised texture and depth together below
// Single-frame denoising always uses channel zero. Avoid the D3D shader
// compiler's warning about dynamic vector indexing.
ao.pdMaterial.fragmentShader = ao.pdMaterial.fragmentShader.replaceAll("noiseTexel[index % 4]", "noiseTexel.x");
// Replace the pass's randomly seeded denoise rotations with a fixed sequence.
let seed = 42;
const noise = ao.pdNoiseTexture.image.data;
for (let i = 0; i < noise.length; i++) {
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
  noise[i] = seed >>> 24;
}

const uniforms = {
  beauty: { value: hdr.texture }, depth: { value: ao.depthTexture }, occlusion: { value: ao.pdRenderTarget.texture },
  nearFar: { value: new THREE.Vector2(camera.near, camera.far) },
  focus: { value: 0 }, aperture: { value: 0 }, tint: { value: new THREE.Color() },
  toneMappingExposure: { value: 1 },
};
const finish = new FullScreenQuad(new THREE.ShaderMaterial({
  uniforms, depthTest: false, depthWrite: false,
  vertexShader: `varying vec2 vUv;
    void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`,
  fragmentShader: `
    varying vec2 vUv;
    uniform sampler2D beauty, occlusion;
    uniform highp sampler2D depth;
    uniform vec2 nearFar;
    uniform float focus, aperture;
    uniform vec3 tint;
    #include <packing>
    #include <tonemapping_pars_fragment>
    float viewDepth(vec2 uv) {
      return -perspectiveDepthToViewZ(texture2D(depth, uv).r, nearFar.x, nearFar.y);
    }
    vec3 lit(vec2 uv, float level) {
      vec3 c = textureLod(beauty, uv, level).rgb;
      return c * mix(0.25, 1.0, texture2D(occlusion, uv).r);
    }
    float mask(vec2 uv, float level) {
      return max(0., textureLod(beauty, uv, level).a - 1.);
    }
    void main() {
      float z = viewDepth(vUv);
      float radius = min(16., aperture * abs(1. - focus / z));
      vec3 color = lit(vUv, 1.);
      if (radius > 0.5) {
        vec2 pixel = 1. / vec2(textureSize(depth, 0));
        float lod = max(1., log2(radius * 0.32));
        vec2 dir = vec2(1., 0.);
        float weight = 1.;
        for (int i = 0; i < 64; ++i) {
          dir = mat2(-0.737369, 0.675490, -0.675490, -0.737369) * dir;
          float r = radius * sqrt((float(i) + 0.5) / 64.);
          vec2 uv = vUv + dir * r * pixel;
          // Keep focused foreground edges out of the distant blur.
          float sampleZ = viewDepth(uv);
          float sampleRadius = aperture * abs(1. - focus / sampleZ);
          float w = sampleZ < z ? smoothstep(r - 1., r + 1., sampleRadius) : 1.;
          color += w * lit(uv, lod);
          weight += w;
        }
        color /= weight;
      }
      color += tint * (0.24 * mask(vUv, 5.) + 0.55 * mask(vUv, 7.) + 0.85 * mask(vUv, 8.));
      gl_FragColor = sRGBTransferOETF(vec4(AgXToneMapping(color), 1.));
    }`,
}));

// Smooth the remaining one-pixel discontinuities in the depth-based blur.
const display = new THREE.WebGLRenderTarget(width, height, { depthBuffer: false });
const aa = new FullScreenQuad(new THREE.ShaderMaterial({
  ...FXAAShader,
  // No mip chain in this target. Explicit LOD avoids implicit derivatives
  // inside the variable-length edge search on D3D11.
  fragmentShader: FXAAShader.fragmentShader.replace("texture( tex2D, uv )", "textureLod( tex2D, uv, 0.0 )"),
}));
aa.material.uniforms.tDiffuse.value = display.texture;
aa.material.uniforms.resolution.value.set(1 / width, 1 / height);

window.__seek = (id, frame) => {
  const shot = shots.find(s => s.shot === id);
  const state = shot?.frames[frame - 1];
  if (!state) throw new RangeError("Unknown shot or frame " + id + " " + frame);
  camera.fov = shot.vfov_deg;
  camera.position.fromArray(state.cam);
  target.fromArray(state.target);
  camera.lookAt(target);
  camera.updateProjectionMatrix();
  car.visible = state.car_visible;
  car.position.copy(car.parent.worldToLocal(new THREE.Vector3().fromArray(state.car)));
  for (const { zone, light, dome } of lamps) {
    const on = state.zone === zone;
    light.intensity = on ? 0.013 : 0;
    dome.emissiveIntensity = on ? 6 : 0;
    if (dome.transparent !== !on) {
      dome.transparent = !on;
      dome.needsUpdate = true;
    }
    dome.opacity = on ? 1 : 0.96;
    if (on) uniforms.tint.value.copy(light.color);
  }
  const focus = camera.position.distanceTo(target);
  uniforms.focus.value = focus;
  uniforms.aperture.value = 0.5 * width * shot.lens_mm ** 2 /
    (shot.fstop * shot.sensor_w_mm * focus * 1000);
  renderer.setRenderTarget(hdr);
  renderer.shadowMap.needsUpdate = true;
  renderer.render(scene, camera);
  renderer.setRenderTarget(null);
  ao.render(renderer);
  renderer.setRenderTarget(display);
  finish.render(renderer);
  renderer.setRenderTarget(null);
  aa.render(renderer);
  const gl = renderer.getContext();
  if (gl.isContextLost() || gl.getError() !== gl.NO_ERROR) throw new Error("WebGL render failed");
};
const gl = renderer.getContext();
const debug = gl.getExtension("WEBGL_debug_renderer_info");
window.__gpu = {
  renderer: gl.getParameter(debug ? debug.UNMASKED_RENDERER_WEBGL : gl.RENDERER),
  vendor: gl.getParameter(debug ? debug.UNMASKED_VENDOR_WEBGL : gl.VENDOR),
  version: gl.getParameter(gl.VERSION), three: THREE.REVISION,
};
window.__ready = true;
