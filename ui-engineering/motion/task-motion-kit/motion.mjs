// Original optional task motion. No delayed state changes, global listeners or dependencies.
const active = new WeakMap();
export function cancelMotion(el) {
  const a = active.get(el);
  if(a){a.cancel();active.delete(el)}
}
export function feedback(el, kind="result") {
  cancelMotion(el);
  if(matchMedia("(prefers-reduced-motion: reduce)").matches || document.hidden || !el.animate) return null;
  const frames={
    result:[{opacity:.7,transform:"translateY(3px)"},{opacity:1,transform:"translateY(0)"}],
    success:[{transform:"scale(.97)"},{transform:"scale(1.025)",offset:.65},{transform:"scale(1)"}],
    reveal:[{opacity:0,transform:"translateY(6px)"},{opacity:1,transform:"translateY(0)"}],
    select:[{opacity:.7},{opacity:1}]
  };
  if(!Object.hasOwn(frames,kind)) throw new RangeError("Unknown feedback");
  const a=el.animate(frames[kind],{duration:kind==="success"?240:160,easing:"cubic-bezier(.2,.75,.25,1)"});
  active.set(el,a);
  a.finished.catch(()=>{}).finally(()=>{if(active.get(el)===a)active.delete(el)});
  return a;
}
export function createMotionScope(elements) {
  const all=[...elements], media=matchMedia("(prefers-reduced-motion: reduce)");
  const cancel=()=>all.forEach(cancelMotion),changed=()=>{if(media.matches)cancel()};
  const visibility=()=>{if(document.hidden)cancel()};
  media.addEventListener("change",changed);document.addEventListener("visibilitychange",visibility);
  return ()=>{cancel();media.removeEventListener("change",changed);document.removeEventListener("visibilitychange",visibility)};
}
// State values are committed immediately. No animated interpolation of measured numbers.
export function updateResult(el,text){el.textContent=text;feedback(el,"result")}
