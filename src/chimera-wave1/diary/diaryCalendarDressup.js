// Dream Girl — original diary/calendar/dress-up system. Muse Fringe, Wave 1 Dec 26.
// No commercial assets/code. His material/look untouched; this is logic only.
export const OUTFIT_SLOTS=['hair','top','bottom','shoes','accessory'];
export class DiaryCalendarDressup {
  constructor({startDay=1,events=[],wardrobe=[]}={}){
    this.day=startDay; this.phase='morning'; this.diary=[]; this.events=events;
    this.wardrobe=new Map(wardrobe.map(w=>[w.id,w]));
    this.equipped=Object.fromEntries(OUTFIT_SLOTS.map(s=>[s,null])); this.savedOutfits={};
  }
  writeDiary(text,mood='neutral'){if(!String(text).trim()) throw new Error('empty diary entry');
    const e={day:this.day,phase:this.phase,mood,text:String(text)}; this.diary.push(e); return e;}
  eventsToday(){return this.events.filter(e=>e.day===this.day);}
  advancePhase(){const order=['morning','afternoon','evening','night']; const i=order.indexOf(this.phase);
    if(i===order.length-1){this.phase='morning'; this.day++; return {day:this.day,phase:this.phase,newDay:true};}
    this.phase=order[i+1]; return {day:this.day,phase:this.phase,newDay:false};}
  equip(itemId){const item=this.wardrobe.get(itemId); if(!item) return {ok:false,reason:'unknown-item'};
    if(!OUTFIT_SLOTS.includes(item.slot)) return {ok:false,reason:'bad-slot'};
    const replaced=this.equipped[item.slot]; this.equipped[item.slot]=itemId; return {ok:true,slot:item.slot,item:itemId,replaced};}
  unequip(slot){if(!OUTFIT_SLOTS.includes(slot)) return {ok:false,reason:'bad-slot'}; const removed=this.equipped[slot]; this.equipped[slot]=null; return {ok:true,slot,removed};}
  saveOutfit(name){this.savedOutfits[name]={...this.equipped}; return this.savedOutfits[name];}
  loadOutfit(name){const o=this.savedOutfits[name]; if(!o) return {ok:false,reason:'unknown-outfit'}; this.equipped={...o}; return {ok:true,equipped:{...this.equipped}};}
  save(){return JSON.stringify({day:this.day,phase:this.phase,diary:this.diary,equipped:this.equipped,savedOutfits:this.savedOutfits});}
  static load(json,defs={}){const s=new DiaryCalendarDressup(defs),d=JSON.parse(json); Object.assign(s,{day:d.day,phase:d.phase,diary:d.diary,equipped:d.equipped,savedOutfits:d.savedOutfits}); return s;}
}
export const demoDefs={startDay:1,events:[{day:1,title:'Demo market day'},{day:2,title:'Demo recital'}],
 wardrobe:[{id:'demo-hair-bow',slot:'hair'},{id:'demo-top',slot:'top'},{id:'demo-skirt',slot:'bottom'},{id:'demo-shoes',slot:'shoes'}]};
