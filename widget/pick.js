// Blindo widget: günün saatine göre rastgele (ama o dilim boyunca sabit) ikon + meydan okuma.
// Sayfa, service worker (importScripts) ve Scriptable betiği aynı mantığı kullanır.
(function(g){
  function hash(s){let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
  function slotOf(data,d){const h=d.getHours();return data.slots.find(s=>h>=s.from&&h<s.to)}
  function nextChange(data,d){const s=slotOf(data,d),n=new Date(d);n.setHours(s.to,0,0,0);return n}
  function pick(data,d){
    d=d||new Date();const s=slotOf(data,d);
    const key=d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()+'-'+s.from;
    const h=hash(key),msgs=data.messages[s.id];
    const piece=data.pieces[h%data.pieces.length];
    return {slot:s.id,piece,msg:msgs[(h>>>8)%msgs.length],
      icon:'widget/icons/'+s.id+'-'+piece+'.png',card:'widget/kart/'+s.id+'-'+piece+'.png',next:nextChange(data,d)};
  }
  g.BlindoWidget={pick,hash,slotOf,nextChange};
})(typeof self!=='undefined'?self:this);
