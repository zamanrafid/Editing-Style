// Pose, expression and camera presets. t = seconds, angles = radians, distances in character heights.
const S=Math.sin, PI=Math.PI;
const walker=(hz,arm,leg,bob,lean=0)=>t=>{const a=S(2*PI*hz*t);return{armL:a*arm,armR:-a*arm,legL:-a*leg,legR:a*leg,bob:Math.abs(a)*bob,lean}};
export const WALK={
  normal:walker(1.6,.5,.6,.03), run:walker(2.8,1.1,1.0,.07,.25), sneak:walker(.9,.2,.45,.02,.35),
  angry:walker(1.9,.8,.7,.06,.12), sad:walker(1.0,.15,.35,.01,.3), proud:walker(1.3,.65,.55,.04,-.08)
};
export const SIT={
  chair:()=>({legL:-PI/2,legR:-PI/2,armL:-.3,armR:-.3,bob:-.25,lean:0}),
  relaxed:()=>({legL:-1.4,legR:-1.4,armL:.5,armR:.5,bob:-.27,lean:-.2}),
  scared:t=>({legL:-1.9,legR:-1.9,armL:-1.3,armR:-1.3,bob:-.3+S(40*t)*.004,lean:.3}),
  floor:()=>({legL:-PI/2,legR:-PI/2,armL:.2,armR:.2,bob:-.28,lean:.05})
};
// eye = open amount, brow = tilt (+ angry, - worried), mouth = [width, open]
export const FACE={
  neutral:{eye:1,brow:0,mouth:[1,0]}, smile:{eye:.9,brow:0,mouth:[1.2,.2]},
  smirk:{eye:.6,brow:.2,mouth:[1.1,0]}, angry:{eye:.7,brow:.5,mouth:[.9,.15]},
  shocked:{eye:1.4,brow:-.3,mouth:[.7,1]}, scared:{eye:1.3,brow:-.5,mouth:[.9,.6]},
  sad:{eye:.7,brow:-.5,mouth:[.8,0],tears:false}, crying:{eye:.15,brow:-.6,mouth:[1,.7],tears:true},
  proud:{eye:.25,brow:0,mouth:[1.2,0]}, sleepy:{eye:.2,brow:0,mouth:[.8,.1]}
};
// d = distance, h = camera height, look = target height, roll = tilt, push = zoom gain over the shot
export const CAMERA={
  wide:{d:5,h:1.4,look:.6,roll:0,push:.06}, medium:{d:2.6,h:1,look:.7,roll:0,push:.08},
  close:{d:1.3,h:.9,look:.85,roll:0,push:.1}, low:{d:2.4,h:.2,look:.9,roll:0,push:.08},
  high:{d:3,h:2.4,look:.5,roll:0,push:.05}, overShoulder:{d:1.8,h:1.05,look:.8,roll:0,push:.07,side:.35},
  dutch:{d:2,h:.8,look:.8,roll:.14,push:.1}, topDown:{d:.3,h:4,look:0,roll:0,push:.04}
};
export const shake=(f,frames=8,px=12)=>f<frames?S(f*2.7)*px*(1-f/frames):0;
