// No IDs, storage, raw referrers or arbitrary parameters. Once per page, not per person.
(() => {
 if(location.origin!=='https://a3152557994-ship-it.github.io'||navigator.doNotTrack==='1'||navigator.globalPrivacyControl)return
 const q=new URLSearchParams(location.search)
 if(q.has('no_counts'))return
 const stream=q.get('test')==='1'?'qa':'live'
 const seen=new Set()
 let ref=''
 try{ref=new URL(document.referrer).hostname}catch{}
 const source=['starterzip','starter','shop','creem','winter','clip','studio','hub','zh'].includes(q.get('via'))?q.get('via'):
    ref==='honghongstudio.itch.io'?'itch':ref===location.hostname?'hub':ref==='studio.yanjiusuo.ltd'?'studio':'other'
 function mark(event){
   if(seen.has(event))return
   seen.add(event)
   fetch('https://honghong-tram-counts.a3152557994.workers.dev/'+stream+'/'+source+'/'+event,{
     method:'POST',credentials:'omit',referrerPolicy:'no-referrer',keepalive:true,cache:'no-store'
   }).catch(()=>{})
 }
 const visible=()=>{if(!document.hidden)mark('view')}
 document.addEventListener('visibilitychange',visible)
 visible()
 const observe=new MutationObserver(()=>{
   const n=document.querySelector('article').dataset.stage
   if(n==='1')mark('open')
   if(n==='3')mark('drink')
   if(n==='4')mark('finish')
 })
 observe.observe(document.querySelector('article'),{attributes:true,attributeFilter:['data-stage']})
 function action(e){
   if(!e.isTrusted || (e.type==='auxclick'&&e.button!==1))return
   const link=e.target.closest('a')
   if(!link)return
   if(link.matches('.download'))mark('zip_click')
   if(link.matches('#kit,.kit')){
     mark('kit_click')
     if(seen.has('zip_click'))mark('kit_after_zip')
     if(seen.has('finish'))mark('kit_after_finish')
   }
   if(link.id==='follow')mark('follow_click')
 }
 document.addEventListener('click',action,true)
 document.addEventListener('auxclick',action,true)
 const film=document.querySelector('video')
 if(film){
   film.addEventListener('playing',()=>mark('video_play'))
   film.addEventListener('ended',()=>mark('video_end'))
 }
})()
