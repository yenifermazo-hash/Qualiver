// Para navegador. El servidor debe volver a validar formato y límites.
export async function prepararImagen(file, {foto=false, maxSide=1920, maxBytes, formato='image/webp', calidad=0.88}={}) {
  if (!Number.isSafeInteger(maxBytes) || maxBytes<1 || !Number.isInteger(maxSide) || maxSide<1 ||
      !['image/webp','image/avif'].includes(formato) || !(calidad>0 && calidad<=1))
    throw new RangeError('Configura límites y formato válidos');
  if (!file.size || !['image/jpeg','image/png','image/webp','image/avif'].includes(file.type))
    throw new TypeError('Imagen vacía o formato no permitido');
  let salida=file;
  // Solo recodificar JPEG fotográfico. Evita aplanar animaciones o transparencias.
  if (foto && file.type==='image/jpeg') {
    const img=await createImageBitmap(file,{imageOrientation:'from-image'});
    try {
      const escala=Math.min(1,maxSide/Math.max(img.width,img.height));
      const c=document.createElement('canvas');
      c.width=Math.max(1,Math.round(img.width*escala));
      c.height=Math.max(1,Math.round(img.height*escala));
      c.getContext('2d').drawImage(img,0,0,c.width,c.height);
      const blob=await new Promise(resolve=>c.toBlob(resolve,formato,calidad));
      if (blob?.type===formato && blob.size>0 && blob.size<file.size)
        salida=new File([blob], file.name.replace(/\.[^.]+$/,'')+'.'+formato.split('/')[1],{type:formato});
    } finally {img.close();}
  }
  if (salida.size>maxBytes) throw new RangeError('Supera el límite de carga');
  return salida;
}
