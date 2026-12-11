// Portable DOM helpers; no app-specific data or global listeners.
export function syncRange(input){
 const min=input.min===''?0:Number(input.min),max=input.max===''?100:Number(input.max),n=input.valueAsNumber;
 const pct=Number.isFinite(n)&&max>min?Math.max(0,Math.min(100,(n-min)/(max-min)*100)):0;
 input.style.setProperty('--ik-fill',pct+'%');return n;
}
export function bindRange(input,output,format=String,onValue=()=>{}){
 const update=()=>{const n=syncRange(input);output.textContent=format(n);onValue(n)};
 input.addEventListener('input',update);update();return {update,dispose:()=>input.removeEventListener('input',update)};
}
export function setMeter(meter,value){
 const min=meter.min,max=meter.max;
 if(!Number.isFinite(value)||!Number.isFinite(min)||!Number.isFinite(max)||max<=min)throw new RangeError('Invalid meter reading');
 meter.value=Math.max(min,Math.min(max,value));return meter.value;
}
export function bindChoice(group,onChange){
 const buttons=Array.from(group.querySelectorAll('button[data-value]'));
 if(!buttons.length||new Set(buttons.map(b=>b.dataset.value)).size!==buttons.length)throw new Error('Choice group needs unique values');
 const set=value=>{const b=buttons.find(x=>x.dataset.value===value);if(!b||b.disabled)throw new Error('Unknown or disabled choice');buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));return value};
 const handler=e=>{const b=e.target.closest('button[data-value]');if(buttons.includes(b)&&!b.disabled)onChange(set(b.dataset.value))};
 group.addEventListener('click',handler);return {set,dispose:()=>group.removeEventListener('click',handler)};
}
export async function readLocalText(file,maxBytes=65536){
 if(!file)throw new Error('Choose a file');if(file.size>maxBytes)throw new Error('File is too large');
 return await file.text();
}
