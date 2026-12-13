/* Licensed-media adapter. Commons metadata is not a blanket rights guarantee. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.KTV_OPEN=api})(globalThis,function(){
'use strict';
const BASE='https://commons.wikimedia.org/w/api.php';
const seed=[
['charge','CHARGE','CHARGE',2022,'Sci-fi','Charge - Blender Open Movie-full movie.webm','UXqq0ZvbOnk'],
['spring','Spring','春 Spring',2019,'Fantasy','Spring - Blender Open Movie.webm','WhWc3b3KhnY'],
['sprite','Sprite Fright','Sprite Fright',2021,'Animation','Sprite Fright - Blender Open Movie-full movie.webm','_cMxraX_5RE'],
['wing','WING IT!','WING IT!',2023,'Comedy','WING IT! - Blender Open Movie-full movie.webm'],
['coffee','Coffee Run','Coffee Run',2020,'Animation','Coffee Run - Blender Open Movie-full movie.webm'],
['hero','HERO','HERO',2018,'Animation','HERO - Blender Open Movie-full movie.webm'],
['glass','Glass Half','Glass Half',2015,'Comedy','Glass Half - Blender Open Movie-full movie.webm'],
['cosmos','Cosmos Laundromat: First Cycle','宇宙洗衣店',2015,'Fantasy','Cosmos Laundromat - First Cycle - Official Blender Foundation release.webm'],
['tears','Tears of Steel','钢铁之泪',2012,'Sci-fi','Tears of Steel in 4k - Official Blender Foundation release.webm'],
['bunny','Big Buck Bunny','大雄兔',2008,'Comedy','Big Buck Bunny 4K.webm'],
['elephants','Elephants Dream','大象之梦',2006,'Sci-fi','Elephants Dream (2006) 1080p24.webm'],
['llama1','Caminandes: Llama Drama','Caminandes 第1集',2013,'Comedy','Caminandes- Llama Drama - Short Movie.ogv',null,'caminandes',1],
['llama2','Caminandes: Gran Dillama','Caminandes 第2集',2013,'Comedy',"Caminandes - Gran Dillama - Blender Foundation's new Open Movie.webm",null,'caminandes',2],
['dweebs','The Daily Dweebs','The Daily Dweebs',2017,'Comedy','The Daily Dweebs - Blender Open Movie-full movie.webm']
].map(([id,name,zh,year,genre,file,video,series,episode])=>({id:'film:'+id,name,zh,year:String(year),genre,kind:'open',provider:'Blender Studio',file:'File:'+file,video:video||undefined,series,episode,summary:'Open film by Blender Studio / Blender Foundation. See the source for credits and license.',url:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(file.replace(/ /g,'_'))}));
function httpsHost(value,hosts){try{const u=new URL(value);return u.protocol==='https:'&&!u.username&&!u.password&&hosts.includes(u.hostname)?u.href:''}catch{return ''}}
function licenseAllowed(s){return /^CC\s+BY(?:-SA)?\s+[1-4]\.\d$/i.test(String(s||'').trim())||/^CC0(?:\s+1\.0)?$/i.test(String(s||'').trim())}
function fromPage(p){const i=p?.imageinfo?.[0],m=i?.extmetadata||{},lic=m.LicenseShortName?.value,url=httpsHost(i?.url,['upload.wikimedia.org']),source=httpsHost(i?.descriptionurl,['commons.wikimedia.org']);if(!url||!source||!licenseAllowed(lic)||!/^video\/(webm|mp4|ogg)$/.test(i.mime||'')||m.Restrictions?.value)return null;return {id:'commons:'+p.pageid,name:String(p.title||'').replace(/^File:/,'').replace(/\.(webm|mp4|ogv)$/i,''),kind:'openvideo',provider:'Wikimedia Commons',genre:'Open video',file:p.title,media:url,image:httpsHost(i.thumburl,['upload.wikimedia.org']),url:source,license:lic,licenseUrl:httpsHost(m.LicenseUrl?.value,['creativecommons.org']),credit:m.Artist?.value||'',summary:m.ImageDescription?.value||'',uploaded:i.timestamp||''}}
function request(params){return BASE+'?'+new URLSearchParams({action:'query',format:'json',formatversion:'2',origin:'*',prop:'imageinfo',iiprop:'url|mime|extmetadata|timestamp',iiurlwidth:'320',...params})}
function exactUrl(files){return request({titles:files.join('|')})}
function searchUrl(query,offset=0){return request({generator:'search',gsrnamespace:'6',gsrsearch:String(query).slice(0,100).replace(/[\r\n]/g,' ')+' filetype:video',gsrlimit:'24',gsroffset:String(Math.max(0,Number(offset)||0))})}
return {seed,fromPage,exactUrl,searchUrl,licenseAllowed,httpsHost};
});
