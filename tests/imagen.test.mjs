import test from 'node:test';
import assert from 'node:assert/strict';
import {prepararImagen} from '../skills/codeai-qualiver/scripts/imagen.mjs';
const file=new File(['123456'],'foto.jpg',{type:'image/jpeg'});
test('conserva originales y comprueba límites',async()=>{
  assert.equal(await prepararImagen(file,{maxBytes:6}),file);
  await assert.rejects(prepararImagen(file,{maxBytes:5}),RangeError);
  await assert.rejects(prepararImagen(new File(['a'],'a.txt'),{maxBytes:5}),TypeError);
});
test('selecciona solo una variante más pequeña y compatible',async()=>{
  globalThis.createImageBitmap=async()=>({width:4000,height:2000,close(){}});
  let blob=new Blob(['12'],{type:'image/webp'});
  globalThis.document={createElement:()=>({getContext:()=>({drawImage(){}}),toBlob(cb){cb(blob);}})};
  const opts={maxBytes:6,foto:true};
  assert.equal((await prepararImagen(file,opts)).name,'foto.webp');
  blob=new Blob(['1234567'],{type:'image/webp'});
  assert.equal(await prepararImagen(file,opts),file);
  blob=new Blob(['1'],{type:'image/png'});
  assert.equal(await prepararImagen(file,opts),file);
});
